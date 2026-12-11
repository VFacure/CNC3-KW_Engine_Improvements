# KW 1.2 engine sites (re-derived 2026-11-14)

Executable: `RetailExe\1.2\cnc3ep1.dat`, 8,860,160 bytes, PE timestamp 0x501830D8 (2012-08, DRM-free build),
LAA bit set on the owner's copy (characteristics 0x123). File SHA-256 (as installed, LAA on)
`14ce459e52366a176cc4b9f1e659089d19da22404060481b61a1cb35c00286ad`; canonical (LAA cleared) hash: see
`src/identity.c` of the TW project (KW entry). KW 1.3 (`RetailExe\1.3`, 24 MB community build with
steam_api) is a different executable and is **not supported** (the installers refuse it).

Method: `tools/port.py` masks every layout-dependent field of a TW 1.9 range (rel32 branch/call targets,
32-bit immediates/displacements pointing into the image) and searches KW's .text; one unique match is
required, and the masked fields of the match give the translation of every engine address the range uses.
Only the unmasked bytes (opcodes, registers, struct offsets, constants) are compared, so a match also
proves that the struct offsets the code uses are the same in KW.

| Feature | TW 1.9 | KW 1.2 | Notes |
|---|---|---|---|
| TheGameLogic / frame offset | 0xC0CA7C / 0x38 | 0xC09AF0 / 0x38 | from the update loop (`cmp eax,[ecx+0x38]`) and the render scheduler |
| GameLogic game mode | +0x11C | **+0x120** | isInMultiplayerGame TW 0x456A65, KW 0x4563E5 (same code, offset differs) |
| FastRenderLock lock fn / wait call | 0x425013 / 0x42501E | 0x4252A1 / 0x4252AC | WaitForSingleObject IAT 0xA281B8 -> 0xA0B170 |
| unlock fn / release call | 0x42AF0E / 0x42AF4C | 0x42B158 / 0x42B196 | ReleaseMutex IAT 0xA2814C -> 0xA0B104 |
| mutex handle, counter, owner | 0xBE0F24, 0xBE1E84, 0xBE1E80 | 0xBDDAA4, 0xBDEA04, 0xBDEA00 | |
| ParticleBucketScan loop | 0x757149..0x7571A1 | 0x77FBD3..0x77FC2B | 88 bytes identical |
| storage fn / its only call | 0x7570B6 / 0x75DB83 | 0x77FB40 / 0x787007 | |
| vertex writer | 0x74B434 | 0x773BCD | |
| PartitionPrefetch loop | 0x98E373 (+268) | 0x951112 | head 0x951122, first jmp 0x951120, resume 0x951127 |
| FastBitFlags any21 | 0x5452EA | 0x54BB19 | |
| nonzero21 | 0x4B079F | 0x4B0955 | |
| and21 | 0x4B07B3 | 0x4B0969 | |
| contains21 | 0x4B0776 | 0x4B092C | |
| match21 | 0x5DF9E1 | 0x60AC6B | |
| match5 (TW) / **match6** (KW) | 0x5DFA28 | 0x60ACB2 | KW's small set is **6 dwords** (forbidden at +0x20, frame 0x18); needs its own replacement |
| FastConditionEvents scan | 0x60E5E3 (+0x61) | 0x63B746 | same offsets (0x13C/0x140, entries 0xB0, 21-dword sets) |
| param ctor / fire / param dtor | 0x4B7616 / 0x60676A / 0x4B764F | 0x4B78C3 / 0x633318 / 0x4B78FC | |
| OrderIssueGuard: AiOrdersManager::issue | (not ported) | 0x5B6C3C..0x5B6DD8 | KW only. Patched: loop entry 0x5B6CF6 (10 bytes), step 0x5B6D7C (7), test 0x5B6D83 (5); uses findOrder 0x59D37A and TheAiOrdersManager 0xC09AC4 |
| UpdatePrefetch loop | 0x5C027F..0x5C0419 | 0x5EEC61..0x5EEDFB | identical except Object field 0x1F8 -> 0x204 (not used by the stubs) |
| A / B patch sites | 0x5C02E1 / 0x5C03A5 | 0x5EECC3 / 0x5EED87 | |
| RenderOncePerTick ratio site | 0x62EB2E | 0x656092 | render fps 0xB89854 -> 0xB7EA80, logic fps 0xB89850 -> 0xB7EA7C |
| Plugin logic-tick hook | 0x5BFD87 | 0x5EE753 | same 9-byte prologue |
| Lua gettop..setglobal | 0x8A8471.. | 0x8C9D20.. | see the KW table in `src/lua_sites.h` |
| lua_open / dobuffer | 0x8B0DA9 / 0x8ABB3D | 0x8D2658 / 0x8CD3EC | |
| script engine init / TheLuaScriptEngine | 0x60F6DC / 0xC0E0D4 | 0x63C828 / 0xC0B2F4 | 27 of 27 matched references agree on the global |
| OOM manager global / registration | 0xBDAB88 / 0x402A93 | 0xBD7708 / 0x402B1E | |
| OOM setter / allocator use / game cb | 0x89D33F / 0x8A0BB5 / 0x4029B5 | 0x8BEBEE / 0x8C2464 / 0x402A40 | callback field +0x4AC unchanged |
| ResearchClock: upgrade-progress reader / patch site | (TW: no mixed buildings in stock) | 0x9B4B0C / 0x9B4B45 | KW only; found from the clock path (UpgradeButton slot 1 -> 0x96D971 -> 0x9B4B0C), docs/RESEARCH_CLOCK.md |
