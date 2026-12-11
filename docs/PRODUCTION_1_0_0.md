# KWEngine 1.0.0: what changed from 0.1.1

The owner played 0.1.1 (with OrderIssueGuard) in Kane's Wrath 1.2 and reported 'the engine modifications are all perfect', so 1.0.0 is the 0.1.1 code with production labelling and production defaults only.

## The complete change
- `src/game.h` (shared source, branch `main` of `CNC3-TW_Engine_Improvements`, worktree `sandbox/shared`): `TWE_KW_VERSION` "0.1.1" to "1.0.0". This is the only line of engine code that changed. The TW line (`TWE_TW_VERSION`, branch `release/tw-1.0`) is untouched.
- `README-KWEngine.txt`: title without "(test release)"; the profiler paragraph no longer says "in this test release"; the plugins paragraph describes the shipped Enabled=1; the known-limits bullet no longer says "test release / not yet in a live game".
- `kits/release/KWEngine.ini`: `[Plugins] Enabled=0` to `Enabled=1` (the owner's order: every `Enabled=` switch on). `[Engine] Enabled=1`, `OrderIssueGuard=1`, `[CrashReport] Enabled=1`, `[Profiler] Enabled=1` were already 1. `ModPlugins=0`, `D3DThread=0` and `RenderOncePerTick=0` stay 0 (experimental, labelled EXPERIMENTAL). The profiler records nothing until Scroll Lock; plugins load only from a `KWEnginePlugins` folder if one exists (none is shipped).
- `build.ps1` of the shared source (tooling, not shipped code): `Clear-PeTimestamps` also zeroes the 16-byte PDB GUID, the same fix as on the TW line (commit 8790e0b), so that builds are byte-identical.

## Proof
- **Binary diff.** The 0.1.1 source was built with the fixed `build.ps1` and compared with the 1.0.0 `d3d9.dll`: exactly 15 bytes differ, all of them the five occurrences of the string "0.1.1" becoming "1.0.0" (three bytes each). No code byte differs.
- **Reproducible.** `build.ps1 -Release` run twice: the first publishes `dist\KWEngine-1.0.0`; the second reports "unchanged (identical rebuild)".
- **Tests.** See "Test run" below.

## Hashes (`dist\KWEngine-1.0.0\SHA256SUMS.txt`)
```
85ba047cae4e350e6545b9cb32b8f6b7d22a15d740e2b588ffbb09ab00594d6f  KWEngineSetup.exe
101470f95f3b7cf15f58296f6d008ad13121dc155e46c0bf76cc80780560bca4  README-KWEngine.txt
4927c3cb8fdc2fc20713a266404e8accd92d268d53494418e0dc55dfa2f141cb  SDK\README-SDK.txt
64cc3a77c03431fa129609675b8954becf6e2b729dd80fcfccaf86d8bd5edbf8  SDK\sample_plugin.c
a36cbeffef61bd63cf903d18f1b7bb8da173ed11ab9d9e927bfb8ccec2a8e618  SDK\sample_plugin.dll
0923f96bcba9d79282cefc6127b97ad723787e9f848ec30eb7ff202ee2efcac3  SDK\twengine_plugin.h
```
The built `d3d9.dll` hash is `f067c2b0cca62e843ee3e8cd3d853316511ea51ee4c38e42a1bafd2cfe42903e`.

## Rollback
`dist\KWEngine-0.1.1` is kept as the one rollback until the owner has played 1.0.0. The 1.0.0 installer upgrades an installed 0.1.1 from its install record; `uninstall` restores the original files byte for byte.

## Test run (2026-11-15, game closed)
`test.ps1` on the final 1.0.0 build: ALL PASSED (327 PASS lines, 0 FAIL): site headers match both executables, engine tests on the Kane's Wrath code in place, profiler, crash report, and the installer scenarios. Two earlier runs were not clean for environmental reasons only: while the game was running a Direct3D device test returned device-lost, and while it was running the installers refuse to start by design; both passed unchanged once the game was closed.

## Installed (owner's Kane's Wrath folder, `RetailExe\1.2`)
Order: KWD3D12 0.1.0 uninstall, KWEngine 0.1.1 uninstall, KWEngine 1.0.0 install (4 GB flag was already on, kept), KWD3D12 1.0.0 install. Owner's ini files saved first in `profiles\owner-ini-backup\pre-1.0.0`. Installed `d3d9.dll` `f067c2b0...903e` (equals the build); `KWEngine.ini` has every `Enabled=1`, `OrderIssueGuard=1`, `D3DThread=0`, `RenderOncePerTick=0`, `ModPlugins=0`, `Chain=KWD3D12.dll`. `status` of both setups: installed, supported. Rollback: KWD3D12 uninstall, KWEngine uninstall, then `dist\KWEngine-0.1.1\KWEngineSetup.exe install --laa` and `dist\KWD3D12-0.1.0` install.
