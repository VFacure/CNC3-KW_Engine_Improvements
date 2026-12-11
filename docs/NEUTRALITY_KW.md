# Behaviour neutrality of every KWEngine switch on Kane's Wrath 1.2 (KWEngine 0.1.0)

Same rule and same arguments as the TW edition (`..\CNC3-TW_Engine_Improvements\docs\NEUTRALITY.md`, which
explains each switch). What is specific to KW: every proof was **re-run on KW's own code**. The engine tests map
`cnc3ep1.dat` at 0x400000 in a test process (engine-image host) and compare the original KW functions with the
replacements, output for output. Numbers below are from `test.ps1` on 2026-11-14. Nothing has run in a live KW
game yet (live test #3, KW section).

| Switch (KWEngine.ini) | Default | KW-specific evidence (exact comparison on KW code) |
|---|---|---|
| `FastRenderLock` | ON | KW lock/unlock functions (0x4252A1 / 0x42B158) run in place on the kernel mutex and on the fast lock: same semantics incl. timeout and ERROR_NOT_OWNER; call sites byte-gated (`test_engine_renderlock`). |
| `ParticleBucketScan` | ON | KW storage function 0x77FB40 and vertex writer 0x773BCD: vertex buffers identical in 4 scenarios + a 20 000-particle scene, also after particles move and a system is removed (`test_engine_particlescan`). |
| `PartitionPrefetch` | ON | KW cell routine 0x9510FF with KW's own Object partition vtable (geometry at entry+0xB4) and distance functions: 82 236 filter/insert events identical over 15 scenarios incl. NaN positions, and on a non-main thread (`test_engine_partquery`). |
| `FastBitFlags` | ON | 6 KW functions, 28 457 inputs: eax and memory identical, registers kept. KW's small set is **6 dwords**: `match6` (0x60ACB2) has its own replacement, 4 373 cases identical (`test_engine_bitsets`). |
| `FastConditionEvents` | ON | KW scan 0x63B746 (byte-identical to TW's apart from call targets): 3000 scenarios, 19 805 events fired, call sequence, arguments, parameters and memory identical, incl. handlers that edit tables during the scan (`test_engine_condevents`). |
| `UpdatePrefetch` | ON | KW scheduler loop 0x5EEC61..0x5EEDFB: 6481 cases, instruction-level identical (`test_engine_updprefetch`). |
| `OrderIssueGuard` (0.1.1) | ON | Crash guard in AiOrdersManager::issue 0x5B6C3C (three byte-gated sites, whole function SHA-gated): the engine's own function runs in the host on engine-layout maps with the engine's own findOrder and removeObject; 3,000 healthy cases (modes 0 and 2, 0-40 objects, the stock swap-remove path) identical to the original in call trace, return value, registers, vector and maps; with removals during the loop, identical wherever the original survives and no crash wherever it crashes (`test_engine_issueguard`). |
| `ResearchClock` (1.1.0) | ON | A display fix in the command bar's upgrade-progress reader 0x9B4B0C (one byte-gated site, whole function SHA-gated; only caller the UI's UpgradeButton). Read-only: it also searches the default queue when the UPGRADE queue lacks the research. 4,000 random buildings: identical to stock except where the research sits in the unit queue of a building that also has an UPGRADE queue, where it now reports that research's progress; no game-logic or AI code calls the reader (`test_engine_researchclock`, docs/RESEARCH_CLOCK.md). |
| `D3DThread` | OFF | Game-independent code; pixel-identical and x87-identical on native D3D9 and on D3D9On12 (`test_d3dthread`, KW build). |
| `RenderOncePerTick` | OFF | KW ratio site 0x656092 (render 30 / logic 15 per second, same as TW), game mode read at GameLogic+0x120 (KW's isInMultiplayerGame 0x4563E5 tests 1 and 5 there, like TW at +0x11C) (`test_engine_renderskip`). |
| `[CrashReport]` | ON | Game-independent; KW's memory-manager registration (0x402B1E), setter and allocator call bytes checked on the KW image (`test_engine_image`, `test_crashreport`, `test_crash_early`, `test_fileio`). |
| `[Profiler]` | ON, idle | Game-independent observation (`test_profiler`). |
| `[Plugins]` | OFF | Logic-tick hook at KW GameLogic::update 0x5EE753 (same prologue); Lua 4.0.1 API at KW addresses, run for real in the host (`test_engine_script`, `test_plugins`). |
| Installer `--laa` | opt-in | One header bit; known KW hashes both ways (canonical `42a95042...`, flag on `14ce459e...`) (`test_setup.ps1 -Game KW`). |

Saves, replays and online play: as on TW, no default-ON switch writes save or replay data or changes a
simulation value, order or random-number use; a KWEngine player stays in lockstep with players without it.
