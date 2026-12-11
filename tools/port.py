"""Finds the Kane's Wrath (KW 1.2) equivalent of a Tiberium Wars (TW 1.9) code range.

The TW range is disassembled; the bytes that depend on the image layout are masked (rel32 branch and
call targets; 32-bit immediates and displacements that point into the image). The masked pattern is
searched in KW's .text. For each match the masked fields are decoded on both sides, which gives a
translation of every engine address the range refers to (called functions, globals, IAT slots).

    python tools/port.py TW_VA LEN [--show]       one range
    python tools/port.py --fn TW_VA [--show]      the whole function (up to the first ret/int3 pad)

Images: TW from ..\\CNC3-TW_Engine_Improvements\\sandbox\\exe\\cnc3game.dat, KW from sandbox\\exe\\cnc3ep1.dat
(override with TWENG_TW / TWENG_KW). Library code: import port; port.find(tw_va, n)."""
import os, sys, struct
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, os.environ.get('TWENG_PYDEPS') or str(ROOT.parent / 'Minimap_Rotator' / 'tools' / 'python_deps'))
import pefile, capstone
from capstone import x86

TW_PATH = os.environ.get('TWENG_TW') or str(ROOT.parent / 'CNC3-TW_Engine_Improvements' / 'sandbox' / 'exe' / 'cnc3game.dat')
KW_PATH = os.environ.get('TWENG_KW') or str(ROOT / 'sandbox' / 'exe' / 'cnc3ep1.dat')


class Img:
    def __init__(self, path):
        self.pe = pefile.PE(path, fast_load=False)
        self.base = self.pe.OPTIONAL_HEADER.ImageBase
        self.mem = bytes(self.pe.get_memory_mapped_image())
        self.lo, self.hi = self.base, self.base + len(self.mem)
        t = [s for s in self.pe.sections if s.Name.startswith(b'.text')][0]
        self.text_lo = self.base + t.VirtualAddress
        self.text_hi = self.text_lo + t.Misc_VirtualSize
        self.text = self.mem[t.VirtualAddress:t.VirtualAddress + t.Misc_VirtualSize]
        self.md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
        self.md.detail = True
        self.iat = {}
        for e in self.pe.DIRECTORY_ENTRY_IMPORT:
            for i in e.imports:
                self.iat[i.address] = (e.dll.decode(), i.name.decode() if i.name else f'#{i.ordinal}')

    def read(self, va, n): o = va - self.base; return self.mem[o:o + n]
    def u32(self, va): return struct.unpack('<I', self.read(va, 4))[0]
    def inside(self, v): return self.lo <= v < self.hi

    def dis(self, va, n):
        return list(self.md.disasm(self.read(va, n), va))

    def fn_len(self, va, limit=0x3000):
        """Bytes up to and including the last ret before int3 padding (or the next function)."""
        end = va
        for ins in self.md.disasm(self.read(va, limit), va):
            end = ins.address + ins.size
            if ins.mnemonic in ('ret', 'retn') and self.read(end, 1) in (b'\xcc', b'\x90'):
                return end - va
            if ins.mnemonic == 'int3':
                return ins.address - va
        return end - va


def mask_of(img, va, n):
    """Pattern bytes and a list of fields (offset, size, kind, tw_value) that were masked."""
    pat = bytearray(img.read(va, n)); care = [True] * n; fields = []
    for ins in img.dis(va, n):
        off = ins.address - va
        if off + ins.size > n:
            break
        if ins.group(x86.X86_GRP_JUMP) or ins.group(x86.X86_GRP_CALL):
            op = ins.operands[0] if ins.operands else None
            if op is not None and op.type == x86.X86_OP_IMM and ins.size >= 5 and ins.bytes[0] in (0xE8, 0xE9, 0x0F):
                rel_off = off + ins.size - 4
                tgt = op.imm & 0xFFFFFFFF
                if not (va <= tgt < va + n):   # targets inside the range move with it
                    for k in range(4): care[rel_off + k] = False
                    fields.append((rel_off, 4, 'rel', tgt))
                continue
        d_off = getattr(ins, 'disp_offset', 0); d_size = getattr(ins, 'disp_size', 0)
        i_off = getattr(ins, 'imm_offset', 0); i_size = getattr(ins, 'imm_size', 0)
        if d_size == 4:
            v = struct.unpack_from('<I', ins.bytes, d_off)[0]
            if img.inside(v):
                for k in range(4): care[off + d_off + k] = False
                fields.append((off + d_off, 4, 'iat' if v in img.iat else 'abs', v))
        if i_size == 4:
            v = struct.unpack_from('<I', ins.bytes, i_off)[0]
            if img.inside(v):
                for k in range(4): care[off + i_off + k] = False
                fields.append((off + i_off, 4, 'abs', v))
    return bytes(pat), care, fields


def search(img, pat, care):
    """All text VAs where pat matches with the mask. Anchors on the longest exact run."""
    best, cur, start = (0, 0), 0, 0
    for i, c in enumerate(care + [False]):
        if c:
            if cur == 0: start = i
            cur += 1
            if cur > best[1]: best = (start, cur)
        else:
            cur = 0
    a_off, a_len = best
    if a_len < 4:
        return []
    anchor = pat[a_off:a_off + a_len]; t = img.text; out = []
    i = t.find(anchor)
    while i != -1:
        s = i - a_off
        if s >= 0 and s + len(pat) <= len(t) and all(not care[k] or t[s + k] == pat[k] for k in range(len(pat))):
            out.append(img.text_lo + s)
        i = t.find(anchor, i + 1)
    return out


_tw = _kw = None
def images():
    global _tw, _kw
    if _tw is None: _tw, _kw = Img(TW_PATH), Img(KW_PATH)
    return _tw, _kw


def translate(tw, kw, tw_va, kw_va, fields):
    """For one match: list of (kind, tw_value, kw_value, note)."""
    out = []
    for off, size, kind, tv in fields:
        raw = struct.unpack('<I', kw.read(kw_va + off, 4))[0]
        if kind == 'rel':
            kv = (kw_va + off + 4 + raw) & 0xFFFFFFFF
        else:
            kv = raw
        note = ''
        if kind == 'iat':
            a, b = tw.iat.get(tv, ('?', '?')), kw.iat.get(kv, ('?', '?'))
            note = f'{a[1]}' + ('' if a[1] == b[1] else f' != {b[1]}  <-- IMPORT MISMATCH')
        out.append((kind, tv, kv, note))
    return out


def find(tw_va, n=None):
    """Returns (matches, fields). n=None: the whole function at tw_va."""
    tw, kw = images()
    if n is None: n = tw.fn_len(tw_va)
    pat, care, fields = mask_of(tw, tw_va, n)
    return search(kw, pat, care), fields, n


def main(argv):
    show = '--show' in argv; argv = [a for a in argv if a != '--show']
    if argv and argv[0] == '--fn':
        tw_va = int(argv[1], 16); n = None
    else:
        tw_va = int(argv[0], 16); n = int(argv[1], 0)
    tw, kw = images()
    m, fields, n = find(tw_va, n)
    print(f'TW {tw_va:08x} +{n}: {len(m)} match(es) in KW: ' + ' '.join(f'{x:08x}' for x in m[:12]))
    for kv in m[:3]:
        for kind, a, b, note in translate(tw, kw, tw_va, kv, fields):
            print(f'   {kind:3} TW {a:08x} -> KW {b:08x} {note}')
    if show:
        for ins in tw.dis(tw_va, n):
            print(f'  {ins.address:08x} {ins.mnemonic:7} {ins.op_str}')


if __name__ == '__main__':
    main(sys.argv[1:])
