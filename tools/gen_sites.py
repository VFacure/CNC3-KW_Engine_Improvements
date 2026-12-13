"""Writes the per-game site headers of the shared TWEngine source:
    ..\\CNC3-TW_Engine_Improvements\\src\\sites_tw19.h   (TW 1.9, cnc3game.dat)
    ..\\CNC3-TW_Engine_Improvements\\src\\sites_kw12.h   (KW 1.2, cnc3ep1.dat)
Addresses come from the table below (KW ones re-derived with tools/port.py, see docs/KW_SITES.md); every
byte gate (SHA-256 of a replaced range, exact bytes of a patched site, first 16 bytes of each Lua API
function) is computed here from the engine images, so the headers always describe the real images.
    python tools/gen_sites.py            write both headers
    python tools/gen_sites.py --check    exit 1 if a written header differs from what would be generated"""
import hashlib, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import port

# The shared source tree to write into: env TWENG_SHARED (e.g. a worktree of its main branch, see build.ps1),
# else the sibling project folder.
import os
OUT = Path(os.environ.get('TWENG_SHARED') or (Path(port.ROOT).parent / 'CNC3-TW_Engine_Improvements')) / 'src'

LUA = ['gettop', 'settop', 'type', 'tonumber', 'tostring', 'pushnil', 'pushnumber', 'pushstring', 'pushcclosure',
       'getglobal', 'setglobal', 'lua_open', 'dobuffer', 'engine_init']

GAMES = {
    'tw19': dict(
        title='Tiberium Wars 1.9 (cnc3game.dat, DRM-free 2012 build)', img='tw',
        GAME_LOGIC=0xC0CA7C, LOGIC_FRAME_OFF=0x38,
        RL_LOCK_FN=0x425013, RL_UNLOCK_FN=0x42AF0E, RL_WAIT_CALL=0x42501E, RL_RELEASE_CALL=0x42AF4C,
        RL_HANDLE=0xBE0F24, RL_COUNTER=0xBE1E84, RL_OWNER=0xBE1E80, RL_CS=0xBE0F0C,
        PS_SCAN_AT=0x757149, PS_CALL_AT=0x75DB83, PS_STORAGE_FN=0x7570B6, PS_FILL_FN=0x74B434,
        PS_VB_LOCK=0x4132A4, PS_VB_UNLOCK=0x40E323, PS_DRAW_HELPER=0x9AC6F9, PS_GLOBAL=0xC15A70,
        PQ_CELL_FN=0x98E360, PQ_GEOM_OFF=0xA8, PQ_OBJ_VTBL=0xAAB244, PQ_DIST_TAB=0xBC6194, PQ_FILTER_FN=0x98A92E, PQ_PUSH_FN=0x98B6E9,
        BF_ANY21=0x5452EA, BF_NONZERO21=0x4B079F, BF_AND21=0x4B07B3, BF_CONTAINS21=0x4B0776, BF_MATCH21=0x5DF9E1,
        BF_MATCHS=0x5DFA28, BF_SMALL_N=5,
        CE_SCAN_AT=0x60E5E3, CE_P_CTOR=0x4B7616, CE_P_DTOR=0x4B764F, CE_FIRE=0x60676A,
        UP_LOOP_AT=0x5C027F, UP_LOOP_END=0x5C0419, UP_A_AT=0x5C02E1, UP_B_AT=0x5C03A5,
        RS_SITE=0x62EB2E, RS_RENDER_FPS=0xB89854, RS_LOGIC_FPS=0xB89850, RS_GAME_MODE_OFF=0x11C, RS_MP_FN=0x456A65,
        TICK_AT=0x5BFD87,
        LUA=[0x8A8471, 0x8A8484, 0x8A859A, 0x8A8802, 0x8A8883, 0x8A89E3, 0x8A8A5A, 0x8A8AEA, 0x8A8B3B, 0x8A8BCD, 0x8A8E97,
             0x8B0DA9, 0x8ABB3D, 0x60F6DC],
        LUA_ENGINE_GLOBAL=0xC0E0D4,
        OOM_MGR_GLOBAL=0xBDAB88, OOM_GAME_CB=0x4029B5, OOM_REG_AT=0x402A93, OOM_SET_AT=0x89D33F, OOM_USE_AT=0x8A0BB5,
        SET_FP_MODE=0x987F55,
    ),
    'kw12': dict(
        title="Kane's Wrath 1.2 (cnc3ep1.dat, DRM-free 2012 build)", img='kw',
        GAME_LOGIC=0xC09AF0, LOGIC_FRAME_OFF=0x38,
        RL_LOCK_FN=0x4252A1, RL_UNLOCK_FN=0x42B158, RL_WAIT_CALL=0x4252AC, RL_RELEASE_CALL=0x42B196,
        RL_HANDLE=0xBDDAA4, RL_COUNTER=0xBDEA04, RL_OWNER=0xBDEA00, RL_CS=0xBDDA8C,
        PS_SCAN_AT=0x77FBD3, PS_CALL_AT=0x787007, PS_STORAGE_FN=0x77FB40, PS_FILL_FN=0x773BCD,
        PS_VB_LOCK=0x413203, PS_VB_UNLOCK=0x40E2BE, PS_DRAW_HELPER=0x992B7B, PS_GLOBAL=0xC11CD0,
        PQ_CELL_FN=0x9510FF, PQ_GEOM_OFF=0xB4, PQ_OBJ_VTBL=0xA9AA64, PQ_DIST_TAB=0xBBCC94, PQ_FILTER_FN=0x94D927, PQ_PUSH_FN=0x94E52B,
        BF_ANY21=0x54BB19, BF_NONZERO21=0x4B0955, BF_AND21=0x4B0969, BF_CONTAINS21=0x4B092C, BF_MATCH21=0x60AC6B,
        BF_MATCHS=0x60ACB2, BF_SMALL_N=6,
        CE_SCAN_AT=0x63B746, CE_P_CTOR=0x4B78C3, CE_P_DTOR=0x4B78FC, CE_FIRE=0x633318,
        UP_LOOP_AT=0x5EEC61, UP_LOOP_END=0x5EEDFB, UP_A_AT=0x5EECC3, UP_B_AT=0x5EED87,
        RS_SITE=0x656092, RS_RENDER_FPS=0xB7EA80, RS_LOGIC_FPS=0xB7EA7C, RS_GAME_MODE_OFF=0x120, RS_MP_FN=0x4563E5,
        TICK_AT=0x5EE753,
        LUA=[0x8C9D20, 0x8C9D33, 0x8C9E49, 0x8CA0B1, 0x8CA132, 0x8CA292, 0x8CA309, 0x8CA399, 0x8CA3EA, 0x8CA47C, 0x8CA746,
             0x8D2658, 0x8CD3EC, 0x63C828],
        LUA_ENGINE_GLOBAL=0xC0B2F4,
        OOM_MGR_GLOBAL=0xBD7708, OOM_GAME_CB=0x402A40, OOM_REG_AT=0x402B1E, OOM_SET_AT=0x8BEBEE, OOM_USE_AT=0x8C2464,
        SET_FP_MODE=0x94AF46,
        IG_FN=0x5B6C3C, IG_MGR_GLOBAL=0xC09AC4, IG_FIND_ORDER=0x59D37A,
        RC_FN=0x9B4B0C, RC_GETPU=0x70126C,
    ),
}

# Fixed lengths (identical code shape in both games; checked below by the masked port).
PS_SCAN_LEN, PQ_LOOP_OFF, PQ_LOOP_LEN, CE_SCAN_LEN, RS_SITE_LEN = 88, 0x13, 268, 0x61, 13
BF_LEN = dict(BF_ANY21=35, BF_NONZERO21=20, BF_AND21=25, BF_CONTAINS21=41, BF_MATCH21=71, BF_MATCHS=71)
OOM_REG_LEN, OOM_SET_LEN, OOM_USE_LEN = 13, 19, 34
# ResearchClock (KW only): the command bar's upgrade-progress reader (0x9B4B0C, 0x95 bytes; its only caller is
# InGameUI::Tactical::UnitAbility::UpgradeButton slot 1 through 0x96D971). Offsets of the patched/used points in it.
RC_LEN = 0x95
RC_OFF = dict(PATCH_AT=0x39, FOUND=0x80, NONE=0x7A, CALL_VIEW=0x07, CALL_LOCAL=0x27, CALL_OWNER=0x30, CALL_GETPU5=0x3D,
              CALL_GETPU=0x4C, CALL_PERCENT=0x82)
# OrderIssueGuard (KW only): AiOrdersManager::issue is 0x19C bytes; offsets of the patched/used points in it.
IG_LEN = 0x19C
IG_OFF = dict(ENTRY_AT=0xBA, BODY=0xCA, EMPTY=0x152, LOOP=0xD0, STEP_AT=0x140, CMP_AT=0x147, AFTER=0x14C, RET=0x175,
              CALL_CANCEL=0x12D, CALL_PUSH=0x13B, CALL_FRONT=0x185, CALL_START_Q=0xDC)


def sha(img, va, n): return hashlib.sha256(img.read(va, n)).hexdigest()
def arr(b): return '{ ' + ','.join(f'0x{x:02x}' for x in b) + ' }'


def gen(key):
    g = GAMES[key]; tw, kw = port.images(); img = tw if g['img'] == 'tw' else kw
    L = [f'/* Engine sites for {g["title"]}.', '   Generated by ..\\CNC3-KW_Engine_Improvements\\tools\\gen_sites.py from the engine image; do not edit.',
         '   Included through game.h only. */', '#pragma once', '']
    def d(name, val, note=''):
        v = f'0x{val:X}u' if isinstance(val, int) else val
        L.append(f'#define TWE_S_{name} {v}' + (f'   /* {note} */' if note else ''))
    raw = bytearray(open(port.TW_PATH if g['img'] == 'tw' else port.KW_PATH, 'rb').read())
    pe = int.from_bytes(raw[0x3c:0x40], 'little'); raw[pe + 22] &= 0xDF          # canonical: LAA bit cleared
    d('EXE_SHA', f'"{hashlib.sha256(raw).hexdigest()}"', 'SHA-256 of the executable with the LAA bit cleared')
    d('GAME_LOGIC', g['GAME_LOGIC'], 'TheGameLogic (GameLogic*)'); d('LOGIC_FRAME_OFF', g['LOGIC_FRAME_OFF'], 'GameLogic frame counter')
    L.append('/* FastRenderLock */')
    for k in ('RL_LOCK_FN', 'RL_UNLOCK_FN', 'RL_WAIT_CALL', 'RL_RELEASE_CALL', 'RL_HANDLE', 'RL_COUNTER', 'RL_OWNER', 'RL_CS'): d(k, g[k])
    d('RL_WAIT_IAT', img.u32(g['RL_WAIT_CALL'] + 2), 'WaitForSingleObject IAT slot')
    d('RL_RELEASE_IAT', img.u32(g['RL_RELEASE_CALL'] + 2), 'ReleaseMutex IAT slot')
    assert img.iat[img.u32(g['RL_WAIT_CALL'] + 2)][1] == 'WaitForSingleObject' and img.iat[img.u32(g['RL_RELEASE_CALL'] + 2)][1] == 'ReleaseMutex'
    L.append('/* ParticleBucketScan */')
    d('PS_SCAN_AT', g['PS_SCAN_AT']); d('PS_SCAN_END', g['PS_SCAN_AT'] + PS_SCAN_LEN)
    for k in ('PS_CALL_AT', 'PS_STORAGE_FN', 'PS_FILL_FN', 'PS_VB_LOCK', 'PS_VB_UNLOCK', 'PS_DRAW_HELPER', 'PS_GLOBAL'): d(k, g[k])
    d('PS_SCAN_BYTES', arr(img.read(g['PS_SCAN_AT'], PS_SCAN_LEN)))
    cb = img.read(g['PS_CALL_AT'], 5); assert cb[0] == 0xE8 and (g['PS_CALL_AT'] + 5 + int.from_bytes(cb[1:], 'little', signed=True)) & 0xFFFFFFFF == g['PS_STORAGE_FN']
    d('PS_CALL_BYTES', arr(cb))
    L.append('/* PartitionPrefetch */')
    lp = g['PQ_CELL_FN'] + PQ_LOOP_OFF
    d('PQ_CELL_FN', g['PQ_CELL_FN']); d('PQ_LOOP_AT', lp); d('PQ_LOOP_LEN', PQ_LOOP_LEN); d('PQ_FIRST_JMP', lp + 0xE); d('PQ_HEAD_AT', lp + 0x10); d('PQ_HEAD_NEXT', lp + 0x15)
    d('PQ_LOOP_SHA', f'"{sha(img, lp, PQ_LOOP_LEN)}"'); d('PQ_GEOM_OFF', g['PQ_GEOM_OFF'], 'partition entry -> geometry (vtbl[0] of the entry)')
    for k in ('PQ_OBJ_VTBL', 'PQ_DIST_TAB', 'PQ_FILTER_FN', 'PQ_PUSH_FN'): d(k, g[k])
    assert img.read(lp + 0xE, 2) == b'\xeb\x03' and img.read(lp + 0x10, 5) == b'\x8b\x4d\x30\x8b\x06'
    L.append('/* FastBitFlags */')
    for k, n in BF_LEN.items():
        d(k, g[k]); d(k + '_LEN', n); d(k + '_SHA', f'"{sha(img, g[k], n)}"')
    d('BF_SMALL_N', g['BF_SMALL_N'], 'dwords in the small flag set'); d('BF_SMALL_FORBID', 8 + 4 * g['BF_SMALL_N'], 'forbidden mask offset in match-small')
    L.append('/* FastConditionEvents */')
    d('CE_SCAN_AT', g['CE_SCAN_AT']); d('CE_SCAN_LEN', CE_SCAN_LEN); d('CE_SCAN_SHA', f'"{sha(img, g["CE_SCAN_AT"], CE_SCAN_LEN)}"')
    for k in ('CE_P_CTOR', 'CE_P_DTOR', 'CE_FIRE'): d(k, g[k])
    L.append('/* UpdatePrefetch */')
    d('UP_LOOP_AT', g['UP_LOOP_AT']); d('UP_LOOP_END', g['UP_LOOP_END'])
    d('UP_A_AT', g['UP_A_AT']); d('UP_A_NEXT', g['UP_A_AT'] + 5); d('UP_B_AT', g['UP_B_AT']); d('UP_B_NEXT', g['UP_B_AT'] + 6)
    d('UP_LOOP_SHA', f'"{sha(img, g["UP_LOOP_AT"], g["UP_LOOP_END"] - g["UP_LOOP_AT"])}"')
    assert img.read(g['UP_A_AT'], 5) == b'\x8b\x06\x8b\x4d\xf4' and img.read(g['UP_B_AT'], 6) == b'\x8b\x06\x4f\x8b\x14\xb8'
    L.append('/* RenderOncePerTick */')
    d('RS_SITE', g['RS_SITE']); d('RS_RESUME', g['RS_SITE'] + RS_SITE_LEN)
    for k in ('RS_RENDER_FPS', 'RS_LOGIC_FPS', 'RS_GAME_MODE_OFF', 'RS_MP_FN'): d(k, g[k])
    sb = img.read(g['RS_SITE'], RS_SITE_LEN)
    assert sb[0] == 0xA1 and int.from_bytes(sb[1:5], 'little') == g['RS_RENDER_FPS'] and int.from_bytes(sb[9:13], 'little') == g['RS_LOGIC_FPS']
    d('RS_SITE_BYTES', arr(sb))
    mp = img.read(g['RS_MP_FN'], 6); assert mp[:2] == b'\x8b\x81' and int.from_bytes(mp[2:], 'little') == g['RS_GAME_MODE_OFF']
    L.append('/* Plugins: logic-tick hook (GameLogic::update) */')
    d('TICK_AT', g['TICK_AT']); assert img.read(g['TICK_AT'], 9) == bytes([0x55, 0x8B, 0xEC, 0x81, 0xEC, 0x74, 0x02, 0x00, 0x00])
    if key == 'tw19':   # Tiberium Wars only: the frame-limiter timer and the single-player late-game features
        L.append("/* Profiler timers: the frame limiter's Sleep(0) wait loop (push 0; call [Sleep]; ... jb), Tiberium Wars only */")
        d('FL_SITE', 0x62EF35)
        L.append("/* Single-player gate (spgate.c): TheRecorder, its mode field, the playback-start store and the phase driver's test */")
        d('SP_RECORDER', 0xC11180); d('SP_REC_MODE_OFF', 0x18); d('SP_PLAY_SET', 0x6363D2); d('SP_PLAY_TEST', 0x62EAD8)
        L.append('/* RelationCache (relcache.c): Player::getRelationship(Team), Player::getRelationship(Player), Team -> controlling player */')
        d('RC2_FN', 0x5762E9); d('RC2_PLAYER_FN', 0x57221A); d('RC2_OWNER_FN', 0x56A305)
        L.append("/* AISpecialPowerThrottle: AISpecialPowerUpdate::update, its evaluation path's sleep tail and the shared epilogue */")
        d('AIT_FN', 0x6B7A4F); d('AIT_FN_LEN', 0x15F); d('AIT_FN_SHA', f'"{sha(img, 0x6B7A4F, 0x15F)}"')
        d('AIT_SITE', 0x6B7B73); d('AIT_RET', 0x6B7BA9)
        L.append('/* AIBuffScanShare: AISpecialPowerAoEBuff vtable (slot 11 = its evaluator), the evaluator, Object -> controlling player */')
        d('ABS_VTBL', 0xAB9D10); d('ABS_FN', 0x7D1AB4); d('ABS_FN_LEN', 0x16A); d('ABS_FN_SHA', f'"{sha(img, 0x7D1AB4, 0x16A)}"')
        d('ABS_PLAYER_FN', 0x6A00A6)
    L.append('/* Lua 4.0.1 C API and the script-engine init (scriptapi.c): address and first 16 bytes */')
    L.append('#define TWE_S_LUA_SITES \\')
    rows = [f'    {{ "{n}", 0x{a:X}, {arr(img.read(a, 16))} }}' for n, a in zip(LUA, g['LUA'])]
    L.append(', \\\n'.join(rows))
    d('LUA_ENGINE_GLOBAL', g['LUA_ENGINE_GLOBAL'], 'TheLuaScriptEngine*')
    L.append('/* Out-of-memory report */')
    for k in ('OOM_MGR_GLOBAL', 'OOM_GAME_CB', 'OOM_REG_AT', 'OOM_SET_AT', 'OOM_USE_AT'): d(k, g[k])
    rb = img.read(g['OOM_REG_AT'], OOM_REG_LEN)
    assert int.from_bytes(rb[2:6], 'little') == g['OOM_MGR_GLOBAL'] and int.from_bytes(rb[8:12], 'little') == g['OOM_GAME_CB']
    d('OOM_REG_BYTES', arr(rb)); d('OOM_SET_BYTES', arr(img.read(g['OOM_SET_AT'], OOM_SET_LEN))); d('OOM_USE_BYTES', arr(img.read(g['OOM_USE_AT'], OOM_USE_LEN)))
    if 'IG_FN' in g:
        L.append('/* OrderIssueGuard: AiOrdersManager::issue (KW only) */')
        f = g['IG_FN']; d('IG_FN', f); d('IG_LEN', IG_LEN); d('IG_SHA', f'"{sha(img, f, IG_LEN)}"')
        for k, o in IG_OFF.items(): d('IG_' + k, f + o)
        d('IG_MGR_GLOBAL', g['IG_MGR_GLOBAL'], 'TheAiOrdersManager*'); d('IG_FIND_ORDER', g['IG_FIND_ORDER'], 'AiOrdersManager::findOrder(id), thiscall')
        b = img.read(f, IG_LEN)
        assert b[0xBA:0xC4] == bytes.fromhex('8b5e043b5e08c6450f00') and b[0x140:0x147] == bytes.fromhex('c6450f0183c304')
        assert b[0x147:0x14C] == bytes.fromhex('3b5e087584') and b[0x175] == 0x5F and b[0xD0:0xD2] == bytes.fromhex('8b03')
        assert img.u32(f + 0x8F) == g['IG_MGR_GLOBAL'] and img.read(g['IG_FIND_ORDER'], 4) == bytes.fromhex('8d442404')
        for k in ('CALL_CANCEL', 'CALL_PUSH', 'CALL_FRONT', 'CALL_START_Q'): assert b[IG_OFF[k]] == 0xE8
    if 'RC_FN' in g:
        L.append('/* ResearchClock: the command bar upgrade-progress reader (KW only) */')
        f = g['RC_FN']; d('RC_FN', f); d('RC_LEN', RC_LEN); d('RC_SHA', f'"{sha(img, f, RC_LEN)}"')
        for k, o in RC_OFF.items(): d('RC_' + k, f + o)
        d('RC_GETPU', g['RC_GETPU'], 'Object::getProductionUpdate(type), thiscall, ret 4')
        b = img.read(f, RC_LEN)
        assert b[0x39:0x3E] == bytes.fromhex('6a058bcfe8') and b[0x48:0x4D] == bytes.fromhex('6aff8bcfe8')  # push 5 / push -1; mov ecx,edi; call
        assert b[0x7A:0x80] == bytes.fromhex('d9e85f5ec9c3') and b[0x80:0x83] == bytes.fromhex('8bc8e8')       # fld1;pop;pop;leave;ret / mov ecx,eax;call
        for k in ('CALL_VIEW', 'CALL_LOCAL', 'CALL_OWNER', 'CALL_GETPU5', 'CALL_GETPU', 'CALL_PERCENT'): assert b[RC_OFF[k]] == 0xE8
        for k in ('CALL_GETPU5', 'CALL_GETPU'): assert f + RC_OFF[k] + 5 + int.from_bytes(b[RC_OFF[k] + 1:RC_OFF[k] + 5], 'little', signed=True) == g['RC_GETPU']
        assert img.read(g['RC_GETPU'], 5) == bytes.fromhex('e9b7ffffff')
    L.append('/* Tests only: the engine routine that sets the x87 mode */')
    d('SET_FP_MODE', g['SET_FP_MODE']); d('SET_FP_MODE_HEAD', arr(img.read(g['SET_FP_MODE'], 6)))
    return '\n'.join(L) + '\n'


def main():
    check = '--check' in sys.argv; bad = 0
    for key in GAMES:
        text = gen(key); p = OUT / f'sites_{key}.h'
        if check:
            if not p.exists() or p.read_text(encoding='ascii') != text: print(f'DIFFERS {p}'); bad = 1
            else: print(f'ok {p.name}')
        else:
            p.write_text(text, encoding='ascii', newline='\n'); print(f'wrote {p}')
    sys.exit(bad)


if __name__ == '__main__':
    main()
