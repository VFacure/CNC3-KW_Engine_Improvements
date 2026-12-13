"""Writes the per-game site headers of the shared TWEngine source:
    ..\\CNC3-TW_Engine_Improvements\\src\\sites_tw19.h   (TW 1.9, cnc3game.dat)
    ..\\CNC3-TW_Engine_Improvements\\src\\sites_tw110.h  (TW 1.10, the 2025 update; image sandbox\\exe110\\cnc3game.dat)
    ..\\CNC3-TW_Engine_Improvements\\src\\sites_kw12.h   (KW 1.2, cnc3ep1.dat)
    ..\\CNC3-TW_Engine_Improvements\\src\\sites_kw13.h   (KW 1.3, the 2025 update; image sandbox\\exe13\\cnc3ep1.dat)
A game whose engine image is missing (a 2025 update not copied into its sandbox) is skipped with a note.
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
        FL_SITE=0x62EF35, RC2_FN=0x5762E9, RC2_PLAYER_FN=0x57221A, RC2_OWNER_FN=0x56A305,
        SP_RECORDER=0xC11180, SP_PLAY_SET=0x6363D2, SP_PLAY_TEST=0x62EAD8,
        AIT_FN=0x6B7A4F, AIT_FN_LEN=0x15F, AIT_SITE=0x6B7B73, AIT_RET=0x6B7BA9,
        ABS_VTBL=0xAB9D10, ABS_FN=0x7D1AB4, ABS_PLAYER_FN=0x6A00A6,
        PH_UPDATE_SITES=[0x98FCB0, 0x98FE90, 0x99016C, 0x990313, 0x9904DC], PH_INIT_FN=0x98F721, PH_CLEAR_FN=0x98F747,
        PH_DESTROY_FN=0x98FA0C, PH_T_MGR_CTOR=0x99075C, PH_T_DATA_CTOR=0x98ACD1, PH_T_MARK_DIRTY=0x98AED0, PH_T_MGR_UPDATE=0x9907EA,
        PH_T_ALLOC_PTR=0xBDAB94, PH_T_FREE_PTR=0xBDAB84,
        PF_PUSHUP=0x98E5C2, PF_ADJUST=0x98E60B, PF_PUSHHEAP=0x98E6BF, PF_POPHEAP=0x98E6F3, PF_CL_AT=0x98EF93, PF_AS_AT=0x98F3E3,
    ),
    'tw110': dict(
        title='Tiberium Wars 1.10 (cnc3game.dat, the 2025 update)', img='tw110',
        GAME_LOGIC=0xBEE574,
        LOGIC_FRAME_OFF=0x38,
        RL_LOCK_FN=0x7479DE,
        RL_UNLOCK_FN=0x74D5B4,
        RL_WAIT_CALL=0x7479E9,
        RL_RELEASE_CALL=0x74D5F2,
        RL_HANDLE=0xBFDE54,
        RL_COUNTER=0xBFEDB4,
        RL_OWNER=0xBFEDB0,
        RL_CS=0xBFDE3C,
        PS_SCAN_AT=0x5B7AEA,
        PS_CALL_AT=0x5BEB9F,
        PS_STORAGE_FN=0x5B7A57,
        PS_FILL_FN=0x5ABA20,
        PS_VB_LOCK=0x5AA460,
        PS_VB_UNLOCK=0x73171B,
        PS_DRAW_HELPER=0x7A1DC2,
        PS_GLOBAL=0xBF4DC0,
        PQ_CELL_FN=0x9E234A,
        PQ_GEOM_OFF=0xA8,
        PQ_OBJ_VTBL=0xAA3D5C,
        PQ_DIST_TAB=0xBDF528,
        PQ_FILTER_FN=0x9DFDB9,
        PQ_PUSH_FN=0x9E1DE5,
        BF_ANY21=0x4718A0,
        BF_NONZERO21=0x4718C3,
        BF_AND21=0x4B313A,
        BF_CONTAINS21=0x5CEC9B,
        BF_MATCH21=0x50DE75,
        BF_MATCHS=0x50DEBC,
        BF_SMALL_N=5,
        CE_SCAN_AT=0x53CA0C,
        CE_P_CTOR=0x49C5AA,
        CE_P_DTOR=0x49C5E3,
        CE_FIRE=0x534B94,
        UP_LOOP_AT=0x4EE600,
        UP_LOOP_END=0x4EE79A,
        UP_A_AT=0x4EE662,
        UP_B_AT=0x4EE726,
        RS_SITE=0x55D94E,
        RS_RENDER_FPS=0xB877C4,
        RS_LOGIC_FPS=0xB877C0,
        RS_GAME_MODE_OFF=0x11C,
        RS_MP_FN=0x40F722,
        TICK_AT=0x4EE108,
        LUA=[0x923376, 0x923389, 0x92349F, 0x923707, 0x923788, 0x9238E8, 0x92395F, 0x9239EF, 0x923A40, 0x923AD2, 0x923D9C, 0x92BCAE, 0x926A42, 0x53DB05],
        LUA_ENGINE_GLOBAL=0xBF041C,
        OOM_MGR_GLOBAL=0xBE1D08,
        OOM_GAME_CB=0x4029B5,
        OOM_REG_AT=0x402A93,
        OOM_SET_AT=0x918244,
        OOM_USE_AT=0x91BABA,
        SET_FP_MODE=0x9DE157,
        FL_SITE=0x55DD55,
        RC2_FN=0x4A3EEC,
        RC2_PLAYER_FN=0x49FD95,
        RC2_OWNER_FN=0x497AB0,
        SP_RECORDER=0xBF34C8,
        SP_PLAY_SET=0x565436,
        SP_PLAY_TEST=0x55D8F8,
        AIT_FN=0x5E4A9B,
        AIT_FN_LEN=0x15F,
        AIT_SITE=0x5E4BBF,
        AIT_RET=0x5E4BF5,
        ABS_VTBL=0xAAF7D8,
        ABS_FN=0x6E8443,
        ABS_PLAYER_FN=0x5CCFE4,
        PH_UPDATE_SITES=[0x9E62A0, 0x9E6480, 0x9E675C, 0x9E6903, 0x9E6ACC],
        PH_INIT_FN=0x9E5CF4,
        PH_CLEAR_FN=0x9E5D1A,
        PH_DESTROY_FN=0x9E5FFC,
        PH_T_MGR_CTOR=0x9E6D2F,
        PH_T_DATA_CTOR=0x9E0693,
        PH_T_MARK_DIRTY=0x9E0892,
        PH_T_MGR_UPDATE=0x9E6DBD,
        PH_T_ALLOC_PTR=0xBE1D14,
        PH_T_FREE_PTR=0xBE1D04,
        PF_PUSHUP=0x9E25AC,
        PF_ADJUST=0x9E25F5,
        PF_PUSHHEAP=0x9E26A9,
        PF_POPHEAP=0x9E26DD,
        PF_CL_AT=0x9E2E89,
        PF_AS_AT=0x9E32D9,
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
        SP_RECORDER=0xC0D25C, SP_PLAY_SET=0x65DE12, SP_PLAY_TEST=0x656036,
        AIT_FN=0x6E0700, AIT_FN_LEN=0x17A, AIT_SITE=0x6E0836, AIT_RET=0x6E0875,
        ABS_VTBL=0xAA67B0, ABS_FN=0x7FC780, ABS_PLAYER_FN=0x6C842B,
        PH_UPDATE_SITES=[0x952978, 0x952B58, 0x952E34, 0x952FDB, 0x9531A4], PH_INIT_FN=0x9523CC, PH_CLEAR_FN=0x9523F2,
        PH_DESTROY_FN=0x9526D4, PH_T_MGR_CTOR=0x953407, PH_T_DATA_CTOR=0x94DCCA, PH_T_MARK_DIRTY=0x94DEC9, PH_T_MGR_UPDATE=0x953495,
        PH_T_ALLOC_PTR=0xBD7714, PH_T_FREE_PTR=0xBD7704,
        PF_PUSHUP=0x951387, PF_ADJUST=0x9513D0, PF_PUSHHEAP=0x951484, PF_POPHEAP=0x9514B8, PF_CL_AT=0x951C3E, PF_AS_AT=0x95208E,
        IG_FN=0x5B6C3C, IG_MGR_GLOBAL=0xC09AC4, IG_FIND_ORDER=0x59D37A, IG_T_REMOVE_FN=0x7AF530,
        RC_FN=0x9B4B0C, RC_GETPU=0x70126C,
    ),
    # Kane's Wrath 1.3 (the 2025 update) is a relink of 1.2's code by the same compiler: every 1.2 address ported
    # with tools/port.py from the 1.2 image to the 1.3 one (unique masked matches; short functions confirmed by
    # their callers, data by the references that hold them, the AoE-buff vtable by its RTTI name).
    'kw13': dict(
        title="Kane's Wrath 1.3 (cnc3ep1.dat, the 2025 update)",
        img='kw13',
        GAME_LOGIC=0xBF7F98,
        LOGIC_FRAME_OFF=0x38,
        RL_LOCK_FN=0x42AAB8,
        RL_UNLOCK_FN=0x430721,
        RL_WAIT_CALL=0x42AAC3,
        RL_RELEASE_CALL=0x43075F,
        RL_HANDLE=0xBE0FD4,
        RL_COUNTER=0xBE1F34,
        RL_OWNER=0xBE1F30,
        RL_CS=0xBE0FBC,
        PS_SCAN_AT=0x61E87A,
        PS_CALL_AT=0x626096,
        PS_STORAGE_FN=0x61E7E7,
        PS_FILL_FN=0x612443,
        PS_VB_LOCK=0x418C6D,
        PS_VB_UNLOCK=0x413CF8,
        PS_DRAW_HELPER=0x948492,
        PS_GLOBAL=0xBFD810,
        PQ_CELL_FN=0x969258,
        PQ_GEOM_OFF=0xB4,
        PQ_OBJ_VTBL=0xA93D28,
        PQ_DIST_TAB=0xBC5F48,
        PQ_FILTER_FN=0x966C2E,
        PQ_PUSH_FN=0x968D77,
        BF_ANY21=0x4B750B,
        BF_NONZERO21=0x4B752E,
        BF_AND21=0x4F9E19,
        BF_CONTAINS21=0x637379,
        BF_MATCH21=0x57811A,
        BF_MATCHS=0x578161,
        BF_SMALL_N=6,
        CE_SCAN_AT=0x5A8D46,
        CE_P_CTOR=0x4E25EB,
        CE_P_DTOR=0x4E2624,
        CE_FIRE=0x5A0918,
        UP_LOOP_AT=0x55C0F8,
        UP_LOOP_END=0x55C292,
        UP_A_AT=0x55C15A,
        UP_B_AT=0x55C21E,
        RS_SITE=0x5C3C4D,
        RS_RENDER_FPS=0xB7D4D0,
        RS_LOGIC_FPS=0xB7D4CC,
        RS_GAME_MODE_OFF=0x120,
        RS_MP_FN=0x44E949,
        TICK_AT=0x55BBEA,
        LUA=[0x8CA549, 0x8CA55C, 0x8CA672, 0x8CA8DA, 0x8CA95B, 0x8CAABB, 0x8CAB32, 0x8CABC2, 0x8CAC13, 0x8CACA5, 0x8CAF6F, 0x8D2E81, 0x8CDC15, 0x5A9E28],
        LUA_ENGINE_GLOBAL=0xBF9FE4,
        OOM_MGR_GLOBAL=0xBDA908,
        OOM_GAME_CB=0x402A40,
        OOM_REG_AT=0x402B1E,
        OOM_SET_AT=0x8BF417,
        OOM_USE_AT=0x8C2C8D,
        SET_FP_MODE=0x974A74,
        SP_RECORDER=0xBFBF4C,
        SP_PLAY_SET=0x5CBC16,
        SP_PLAY_TEST=0x5C3BF1,
        AIT_FN=0x64D9DA,
        AIT_FN_LEN=0x17A,
        AIT_SITE=0x64DB10,
        AIT_RET=0x64DB4F,
        ABS_VTBL=0xA9F5B0,
        ABS_FN=0x7506F2,
        ABS_PLAYER_FN=0x63564B,
        PH_UPDATE_SITES=[0x96D1AA, 0x96D38A, 0x96D666, 0x96D80D, 0x96D9D6],
        PH_INIT_FN=0x96CC1B,
        PH_CLEAR_FN=0x96CC41,
        PH_DESTROY_FN=0x96CF06,
        PH_T_MGR_CTOR=0x96DC56,
        PH_T_DATA_CTOR=0x9674EC,
        PH_T_MARK_DIRTY=0x9676EB,
        PH_T_MGR_UPDATE=0x96DCE4,
        PH_T_ALLOC_PTR=0xBDA914,
        PH_T_FREE_PTR=0xBDA904,
        PF_PUSHUP=0x9694DF,
        PF_ADJUST=0x969528,
        PF_PUSHHEAP=0x9695DC,
        PF_POPHEAP=0x969610,
        PF_CL_AT=0x969D96,
        PF_AS_AT=0x96A1E6,
        IG_FN=0x52407B,
        IG_MGR_GLOBAL=0xBF7F6C,
        IG_FIND_ORDER=0x50AA67,
        IG_T_REMOVE_FN=0x5FB18B,
        RC_FN=0x79A243,
        RC_GETPU=0x66E31D,
    ),
}

# Engine images by table 'img': 'tw' / 'kw' are port.py's images (TW 1.9, KW 1.2); the 2025 updates live in each
# project's sandbox (env TWENG_TW110 / TWENG_KW13 override).
IMAGES = {
    'kw13': os.environ.get('TWENG_KW13') or str(Path(port.ROOT) / 'sandbox' / 'exe13' / 'cnc3ep1.dat'),
    'tw110': os.environ.get('TWENG_TW110') or str(Path(port.ROOT).parent / 'CNC3-TW_Engine_Improvements' / 'sandbox' / 'exe110' / 'cnc3game.dat'),
}
_extra = {}
def image(name):
    """(Img, file path) for a table's 'img'."""
    if name == 'tw': return port.images()[0], port.TW_PATH
    if name == 'kw': return port.images()[1], port.KW_PATH
    if name not in _extra: _extra[name] = port.Img(IMAGES[name])
    return _extra[name], IMAGES[name]
def have_image(name): return name in ('tw', 'kw') or Path(IMAGES[name]).exists()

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



def rel_target(img, at):
    return (at + 5 + int.from_bytes(img.read(at + 1, 4), 'little', signed=True)) & 0xFFFFFFFF


def late(g, img, d, L):
    """The late-game features (single player gate, BroadphasePairHash, PartitionQueryFast, AISpecialPowerThrottle,
    AIBuffScanShare): the same code shape in both games, checked here; every byte gate comes from the image."""
    L.append("/* Single-player gate (spgate.c): TheRecorder, its mode field, the playback-start store and the phase driver's test */")
    d('SP_RECORDER', g['SP_RECORDER']); d('SP_REC_MODE_OFF', 0x18); d('SP_PLAY_SET', g['SP_PLAY_SET']); d('SP_PLAY_TEST', g['SP_PLAY_TEST'])
    mp = img.read(g['RS_MP_FN'], 14); ps = img.read(g['SP_PLAY_SET'], 12); pt = img.read(g['SP_PLAY_TEST'], 13)
    assert mp[6:] == bytes.fromhex('83f801740883f805')                                  # cmp eax,1; je; cmp eax,5
    assert ps[0] == 0xA1 and img.u32(g['SP_PLAY_SET'] + 1) == g['SP_RECORDER'] and ps[5:] == bytes.fromhex('c7401801000000')
    assert pt[0] == 0xA1 and img.u32(g['SP_PLAY_TEST'] + 1) == g['SP_RECORDER'] and pt[5:8] == bytes.fromhex('85c074') and pt[9:] == bytes.fromhex('83781801')
    d('SP_MP_FN_BYTES', arr(mp)); d('SP_PLAY_SET_BYTES', arr(ps)); d('SP_PLAY_TEST_BYTES', arr(pt))
    L.append('/* BroadphasePairHash (pairhash.c): the five bucket divisions of the broadphase update and the table helpers */')
    sites = g['PH_UPDATE_SITES']
    for a in sites: assert img.read(a, 9) == bytes.fromhex('33d2bf7b2b0000f7f7')
    d('PH_UPDATE_SITES', '{ ' + ', '.join(f'0x{a:X}u' for a in sites) + ' }')
    d('PH_INIT_FN', g['PH_INIT_FN'], 'thiscall(table): zero buckets, iterator and free list; returns table')
    d('PH_CLEAR_FN', g['PH_CLEAR_FN'], 'thiscall(table): every entry to the free list')
    d('PH_DESTROY_FN', g['PH_DESTROY_FN'], 'thiscall(table): free every chain and the free list')
    fc = rel_target(img, g['PH_DESTROY_FN'] + 0xB); assert fc == rel_target(img, g['PH_DESTROY_FN'] + 0x21)
    d('PH_FREE_CHAIN', fc, 'thiscall(table; head) ret 4: frees a chain')
    assert img.read(fc, 8) == bytes.fromhex('8b44240485c07412')
    d('PH_INIT_BYTES', arr(img.read(g['PH_INIT_FN'], 0x26))); d('PH_CLEAR_BYTES', arr(img.read(g['PH_CLEAR_FN'], 0x33)))
    d('PH_DESTROY_BYTES', arr(img.read(g['PH_DESTROY_FN'], 0x29)))
    L.append('/* Tests only (test_engine_pairhash.c): PartitionManager ctor and update, partition-data ctor, mark-dirty, engine new/delete */')
    for k in ('PH_T_MGR_CTOR', 'PH_T_DATA_CTOR', 'PH_T_MARK_DIRTY', 'PH_T_MGR_UPDATE', 'PH_T_ALLOC_PTR', 'PH_T_FREE_PTR'): d(k, g[k])
    assert img.read(g['PH_T_MARK_DIRTY'], 4) == bytes.fromhex('83791000')
    L.append('/* PartitionQueryFast (partfast.c): the search queue heap routines and the two loop tops */')
    for k in ('PF_PUSHUP', 'PF_ADJUST', 'PF_PUSHHEAP', 'PF_POPHEAP'): d(k, g[k])
    d('PF_CL_AT', g['PF_CL_AT'], 'closest search, top of the per-object loop (esi = node, next at +0x14)'); d('PF_CL_NEXT', g['PF_CL_AT'] + 7)
    d('PF_AS_AT', g['PF_AS_AT'], 'all-objects scan, top of its loop (esi = node, next at +0x0C)'); d('PF_AS_NEXT', g['PF_AS_AT'] + 5)
    assert img.read(g['PF_CL_AT'], 7) == bytes.fromhex('d9450c51d91c24') and img.read(g['PF_AS_AT'], 5) == bytes.fromhex('8b4e048b01')
    assert rel_target(img, g['PF_PUSHHEAP'] + 0x29) == g['PF_PUSHUP'] and rel_target(img, g['PF_POPHEAP'] + 0x32) == g['PF_ADJUST']
    d('PF_PUSHUP_BYTES', arr(img.read(g['PF_PUSHUP'], 0x49))); d('PF_ADJUST_BYTES', arr(img.read(g['PF_ADJUST'], 0x7E)))
    d('PF_PUSHHEAP_BYTES', arr(img.read(g['PF_PUSHHEAP'], 0x34))); d('PF_POPHEAP_BYTES', arr(img.read(g['PF_POPHEAP'], 0x3D)))
    L.append("/* AISpecialPowerThrottle: AISpecialPowerUpdate::update, its evaluation path's sleep tail and the shared epilogue */")
    f, n = g['AIT_FN'], g['AIT_FN_LEN']
    d('AIT_FN', f); d('AIT_FN_LEN', n); d('AIT_FN_SHA', f'"{sha(img, f, n)}"'); d('AIT_SITE', g['AIT_SITE']); d('AIT_RET', g['AIT_RET'])
    assert img.read(g['AIT_SITE'], 10)[:8] == bytes.fromhex('8b4e188b01ff5010') and img.read(g['AIT_SITE'] + 8, 1) == b'\xeb'
    assert g['AIT_SITE'] + 10 + img.read(g['AIT_SITE'] + 9, 1)[0] == g['AIT_RET'] and img.read(g['AIT_RET'], 5) == bytes.fromhex('5f5e5bc9c3')
    assert f + n == g['AIT_RET'] + 5
    L.append('/* AIBuffScanShare: AISpecialPowerAoEBuff vtable (slot 11 = its evaluator), the evaluator, Object -> controlling player */')
    d('ABS_VTBL', g['ABS_VTBL']); d('ABS_FN', g['ABS_FN']); d('ABS_FN_LEN', 0x16A); d('ABS_FN_SHA', f'"{sha(img, g["ABS_FN"], 0x16A)}"')
    d('ABS_PLAYER_FN', g['ABS_PLAYER_FN'])
    assert img.u32(g['ABS_VTBL'] + 11 * 4) == g['ABS_FN']
    pb = img.read(g['ABS_PLAYER_FN'], 6); assert pb[:2] == b'\x8b\x89'
    d('ABS_UNIT_TEAM_OFF', img.u32(g['ABS_PLAYER_FN'] + 2), 'tests only: Object -> its team, read by the player getter')

def gen(key):
    g = GAMES[key]; img, img_path = image(g['img'])
    L = [f'/* Engine sites for {g["title"]}.', '   Generated by ..\\CNC3-KW_Engine_Improvements\\tools\\gen_sites.py from the engine image; do not edit.',
         '   Included through game.h only. */', '#pragma once', '']
    def d(name, val, note=''):
        v = f'0x{val:X}u' if isinstance(val, int) else val
        L.append(f'#define TWE_S_{name} {v}' + (f'   /* {note} */' if note else ''))
    raw = bytearray(open(img_path, 'rb').read())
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
    if 'FL_SITE' in g:   # Tiberium Wars only so far: the frame-limiter timer
        L.append("/* Profiler timers: the frame limiter's Sleep(0) wait loop (push 0; call [Sleep]; ... jb), Tiberium Wars only */")
        d('FL_SITE', g['FL_SITE'])
    if 'RC2_FN' in g:    # Tiberium Wars only so far: RelationCache
        L.append('/* RelationCache (relcache.c): Player::getRelationship(Team), Player::getRelationship(Player), Team -> controlling player */')
        d('RC2_FN', g['RC2_FN']); d('RC2_PLAYER_FN', g['RC2_PLAYER_FN']); d('RC2_OWNER_FN', g['RC2_OWNER_FN'])
    late(g, img, d, L)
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
        d('IG_T_REMOVE_FN', g['IG_T_REMOVE_FN'], 'tests only: SpecialPowerGroupOrder::removeObject, thiscall')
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
        assert img.read(f + 0x8D, 2) == bytes.fromhex('d80d')            # fmul dword [scale]
        d('RC_T_PCT_SCALE', img.u32(f + 0x8F), 'tests only: the float the reader multiplies the percent by')
    L.append('/* Tests only: the engine routine that sets the x87 mode */')
    d('SET_FP_MODE', g['SET_FP_MODE']); d('SET_FP_MODE_HEAD', arr(img.read(g['SET_FP_MODE'], 6)))
    return '\n'.join(L) + '\n'


def main():
    check = '--check' in sys.argv; bad = 0
    for key in GAMES:
        if not have_image(GAMES[key]['img']): print(f'skipped sites_{key}.h: no engine image {IMAGES[GAMES[key]["img"]]}'); continue
        text = gen(key); p = OUT / f'sites_{key}.h'
        if check:
            if not p.exists() or p.read_text(encoding='ascii') != text: print(f'DIFFERS {p}'); bad = 1
            else: print(f'ok {p.name}')
        else:
            p.write_text(text, encoding='ascii', newline='\n'); print(f'wrote {p}')
    sys.exit(bad)


if __name__ == '__main__':
    main()
