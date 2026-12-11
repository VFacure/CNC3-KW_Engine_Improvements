# KWEngine 1.1.0: what changed from 1.0.0 (Tiberium Noon earlier work, 2026-11-22)

One new switch, `[Engine] ResearchClock=1`: the research clock and its dark overlay on Kane's Wrath buildings that both
train units and research (Hand of Nod, Secret Shrine, mod crawlers). Analysis, patch and proof: `docs/RESEARCH_CLOCK.md`.

## The complete change
- Shared source (`main` of `CNC3-TW_Engine_Improvements`, worktree `sandbox/shared`, commit `fe60a6d`, pushed):
  `src/researchclock.c` and `tests/test_engine_researchclock.c` (new); `src/dllmain.c` (the switch, KW builds only);
  `src/twe.h` (two prototypes); `src/sites_kw12.h` (the `TWE_S_RC_*` sites, generated); `src/game.h`
  (`TWE_KW_VERSION` 1.0.0 -> 1.1.0); `build.ps1` (the new source in the DLL and engine-test link lists). The TW
  build is unchanged in behaviour (no `TWE_S_RC_FN` in `sites_tw19.h`; both changed files compile for TW with `-Werror`).
- This project: `tools/gen_sites.py` (the ResearchClock sites and their byte assertions), `kits/release/KWEngine.ini`
  (`ResearchClock=1` with its comment), `README-KWEngine.txt` (title 1.1.0, the switch described).

## Proof
- `test.ps1` on the final build, game closed: ALL PASSED (336 PASS, 0 FAIL), site headers match both executables,
  `test_engine_researchclock` (4,000 random buildings on the real 0x9B4B0C: identical to stock except the fixed case),
  every earlier engine test, and the installer scenarios.
- `build.ps1 -Release` repeated: "unchanged (identical rebuild)".
- Tiberium Noon `tools/validate_c42.py --single` PASSES on the deployed 0.1.10 data (research queues stay UPGRADE).

## Hashes (`dist\KWEngine-1.1.0\SHA256SUMS.txt`)
```
04363fd250f737ba31dfe0448b91bfce22c091dc60f3b3ec8a6636c6ae7362f5  KWEngineSetup.exe
d8a3e993b8a984ba4c2d6f9fd7d8d1791ba602aa66b64f9320ca8e254ec88c5b  README-KWEngine.txt
4927c3cb8fdc2fc20713a266404e8accd92d268d53494418e0dc55dfa2f141cb  SDK\README-SDK.txt
64cc3a77c03431fa129609675b8954becf6e2b729dd80fcfccaf86d8bd5edbf8  SDK\sample_plugin.c
a36cbeffef61bd63cf903d18f1b7bb8da173ed11ab9d9e927bfb8ccec2a8e618  SDK\sample_plugin.dll
0923f96bcba9d79282cefc6127b97ad723787e9f848ec30eb7ff202ee2efcac3  SDK\twengine_plugin.h
```
The built `d3d9.dll`: `e13edd8073b1e998ffe6e0215dfb1e248beaa485b04fa4a692070329050e873a`.

## Installed (owner's Kane's Wrath folder, `RetailExe\1.2`), 2026-11-22, game closed
Owner files saved first in `profiles\owner-ini-backup\pre-1.1.0` (both inis, both install records, the
`KWEnginePlugins` folder with BypassGlobalConquest, and `pre-install-hashes.txt`).
Order: KWD3D12 1.0.0 uninstall, KWEngine 1.0.0 uninstall ("original files restored and verified"), KWEngine 1.1.0
install, KWD3D12 1.0.0 install (sets `Chain=KWD3D12.dll` again). `status` of both: installed, supported.
After: `d3d9.dll` `e13edd80...873a` (equals the build); `KWD3D12.dll`, `dinput8.dll`, `dsound.dll`, `cnc3ep1.dat`
(`14ce459e...`, 4 GB flag kept on) and `KWD3D12.ini` byte-identical to before; `KWEngine.ini` identical to the owner's
except the four added `ResearchClock` lines; `KWEnginePlugins` untouched.

## Rollback
- Switch only: `[Engine] ResearchClock=0` in `KWEngine.ini`.
- Whole package: `KWD3D12Setup.exe uninstall`, `KWEngineSetup.exe uninstall` (1.1.0), then
  `dist\KWEngine-1.0.0\KWEngineSetup.exe install` and `..\CNC3-KW_D3D12\dist\KWD3D12-1.0.0\KWD3D12Setup.exe install`.
  `dist\KWEngine-1.0.0` is kept as the one rollback until the owner has played 1.1.0.

## Live test (owner)
See `docs/RESEARCH_CLOCK.md`, "Live test".
