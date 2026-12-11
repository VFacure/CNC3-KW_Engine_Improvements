# Decisions for the KW edition (do not re-litigate without new evidence)

The decisions of `..\CNC3-TW_Engine_Improvements\docs\DECISIONS.md` apply unchanged (d3d9.dll proxy loader,
canonical hash with the LAA bit cleared, byte gates on every patched site, engine-image tests, reproducible
Zig builds, D3D12 package coexistence, optional 4 GB flag). Additionally:

1. **One shared source, two products** (2026-11-14). The KW edition is the TW source compiled with
   `-DTWE_GAME_KW`; nothing is copied. Each build recognises only its own game's executable (the identity
   table holds one canonical hash), so KWEngine does nothing on TW and the reverse; each installer refuses
   the other game's executable (tested).
2. **Names**: KWEngine (`KWEngine.ini`, `.log`, `KWEngineSetup.exe`, `KWEnginePlugins\`, marker export
   `KWEngine_Version`), version line of its own (`TWE_KW_VERSION`, starting at 0.1.0). The plugin API stays the
   "TWEngine plugin API" (one SDK for both games; `exe_kind` 2 = KW 1.2).
3. **Generated sites**: every KW address and gate comes from `tools\gen_sites.py`, which also regenerates the
   TW header and reproduces the TW gates exactly (the check that the generator is right). `test.ps1` fails when
   a header is stale.
4. **Supported executable: KW 1.2 only** (the DRM-free 2012 build the owner runs, 8,860,160 bytes). KW 1.3
   (`RetailExe\1.3`, a 24 MB community build with steam_api) is a different program and is refused.
5. **Where KW differs, the code follows KW, never the other way round**: the small flag set is 6 dwords
   (match6, forbidden mask at +0x20); GameLogic's game mode is at +0x120; a partition entry's geometry is at
   +0xB4. Everything else the improvements touch is byte-identical code (masked comparison, `docs\KW_SITES.md`).
6. **Building while the TW tree is on its release branch** (2026-11-15). `..\CNC3-TW_Engine_Improvements` has
   `release/tw-1.0` checked out (TW production), which has no `game.h`. The KW edition builds from a git worktree of
   that repository's `main` branch at `sandbox\shared` (gitignored; `git -C ..\CNC3-TW_Engine_Improvements worktree add
   ..\CNC3-KW_Engine_Improvements\sandbox\shared main`). `build.ps1`, `test.ps1` and `tools\gen_sites.py` use
   `TWENG_SHARED`, else `sandbox\shared`, else the sibling folder. KW commits to `main` stay local until the owner
   says KW is good. `gen_sites.py` needs the TW image too: `TWENG_TW` (the TW 1.9 `cnc3game.dat`) when the TW
   project's `sandbox\exe` copy is absent.
7. **Crash guards are engine work too** (2026-11-15). `OrderIssueGuard` is not a speed-up but a guard against a
   stock use-after-free; it follows the same rules (byte gates, neutral when nothing goes wrong, proven on the KW
   code) and is on by default. Content workarounds stay possible, but a stock engine defect is fixed in the engine.

8. **The research clock is fixed in the reader, not in the click** (2026-11-22, Tiberium Noon earlier work). The
   research of a building with a unit queue lands in its default (unit) queue (`Object::doCommandButton` 0x71E4D5).
   Changing where it lands would be a game-logic change (timing; desync against players without KWEngine), so the
   command bar's progress reader 0x9B4B0C is taught to look there too. On by default: it is read-only display code,
   identical to stock everywhere stock was right (docs/RESEARCH_CLOCK.md). Decision 6's "KW commits to main stay local
   until the owner says KW is good" is superseded by the workspace's standing order (keep GitHub up to date, push
   without asking): the shared `main` and this repository are pushed.
