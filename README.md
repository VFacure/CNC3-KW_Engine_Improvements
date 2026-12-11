# Engine Improvements for C&C 3: Kane's Wrath (KWEngine)

**Big battles, less stutter, two stock bugs fixed. Same game.**

Kane's Wrath battles get heavy fast: more factions, more particles, more units, and the frame rate pays for it.
KWEngine fixes some of the slowest parts of the engine while the game runs, so large battles play more smoothly. It
also fixes two bugs the game has always had. Every unit, shot and result stays exactly as it was.

## What you get

- **Smoother big battles.** Particle effects no longer get slower and slower as a match goes on. Drawing calls stop
  paying for a Windows lock thousands of times a frame. The simulation spends less time waiting on memory, and its
  unit-flag and condition-event checks run faster.
- **Exactly the same results.** Each improvement is proven against the game's own code to give identical answers, so
  saves, replays and online games are safe. You can play online with friends who don't have it.
- **Two stock bugs fixed:**
  - **A crash when orders vanish mid-command.** The game could crash when an order was cancelled while it was still
    being handed to a group of units; choosing the free Nod Offensive Crawler in Flaming Resonance was one way to hit
    it. A guard now ends that step safely.
  - **The missing research clock.** Buildings that train units and also research (the Hand of Nod, the Secret
    Shrine, a mod's crawler) never showed the clock and dark overlay on the tech being researched. Now they do.
- **Crash reports that help.** If the game crashes, KWEngine writes a short report (what failed, where, and which
  DLLs were loaded) beside the game, so you can tell whether the game, a mod or a driver was at fault.
- **Works with your mods.** It sits beside the base game, so every mod that runs on Kane's Wrath 1.2 gets it too.
- **Easy to undo.** The installer backs up anything it replaces and restores it byte for byte on uninstall. It never
  changes your saves, replays or game data.

Two experimental switches (a second drawing thread, and drawing one frame per tick when the game falls behind) are
**off by default**. Leave them off unless you want to try them.

## Install

1. Close the game.
2. Download `KWEngineSetup.exe` from [Releases](https://github.com/VFacure/CNC3-KW_Engine_Improvements/releases/latest).
3. Run it and press **I** to install. It finds your game; if it doesn't, run
   `KWEngineSetup.exe install --path "<game folder>"`.

**Uninstall:** close the game, run `KWEngineSetup.exe` and press **U**.

The installer can also set the usual "4 GB patch" flag on the game, if it isn't set already. Uninstall puts the
original file back.

## Compatibility

- **Kane's Wrath 1.2** from any store (retail, The First Decade, Origin and the EA app, Steam), with or without the
  4 GB patch, gets every improvement. Most mods run on 1.2.
- On the **2025 update (1.3)** the installer still installs, but the engine improvements stay off and
  `KWEngine.log` says so. The game plays normally.
- Works alongside other Direct3D wrappers, such as the
  [Direct3D 12 package](https://github.com/VFacure/CNC3-KW_D3D12): the installer keeps an existing `d3d9.dll` and
  loads it through KWEngine.
- Playing **Tiberium Wars**? Get [Engine Improvements for Tiberium Wars](https://github.com/VFacure/CNC3-TW_Engine_Improvements).
- Goes well with [Minimap Rotator](https://github.com/VFacure/CNC3-KW_Minimap_Rotator),
  [Zoom Limit Remover](https://github.com/VFacure/CNC3-KW_Zoom_LimitRemover) and
  [Bypass Global Conquest](https://github.com/VFacure/CNC3-KW_BypassGlobalConquest).

Every switch is in `KWEngine.ini` beside the game, explained line by line in `README-KWEngine.txt`.

## Credits

- Hooks by [MinHook](https://github.com/TsudaKageyu/minhook) (Tsuda Kageyu, BSD licence).
- Command & Conquer 3 is a trademark of Electronic Arts. This mod is not affiliated with or endorsed by EA.

---

## For modders / building from source

### What the DLL does

`d3d9.dll` loads beside `cnc3ep1.dat` (in `RetailExe\1.2`) as a Direct3D 9 proxy. It forwards Direct3D to Windows
(or to the next wrapper in the chain) and installs its improvements in memory with MinHook. It never writes the game
executable, the `.big` archives, saves or replays. It runs no background service and contains no network code. Its
only file output is `KWEngine.log`, the crash reports, and profiler reports when you ask for one.

It recognises Kane's Wrath 1.2 by its code layout, not by a file hash. Each improvement checks the bytes it patches
before touching them; if they differ, that improvement stays off and the log says why.

### Plugins and profiler

- **Plugins** (`[Plugins]` in `KWEngine.ini`): native DLLs in `RetailExe\1.2\KWEnginePlugins` can run code every
  frame and every logic tick, patch the game where its bytes match, and add new Lua functions for map and mod
  scripts. The SDK (header and sample plugin) ships in the release and is in `release/SDK`. A plugin that changes the
  simulation desyncs online games unless every player has it.
- **Profiler** (`[Profiler]`): press **Scroll Lock** in game to record up to three minutes, then read the report
  beside the game. It records nothing until you press the key.

### How it is built

The C source is **shared** with the Tiberium Wars edition, so the two cannot drift apart. The `src`, `tests`, `sdk`
and `third_party` folders of [CNC3-TW_Engine_Improvements](https://github.com/VFacure/CNC3-TW_Engine_Improvements)
are compiled here with `-DTWE_GAME_KW`. Its `src/game.h` selects the game, and every Kane's Wrath engine address
and byte check is in its `src/sites_kw12.h`, generated by `tools/gen_sites.py` in this repository from the game
file.

On Windows, with [Zig 0.13.0](https://ziglang.org/download/0.13.0/) and Python 3:

```powershell
git clone https://github.com/VFacure/CNC3-TW_Engine_Improvements      # beside this folder
copy "<game folder>\RetailExe\1.2\cnc3ep1.dat" sandbox\exe\           # read by the tests, never run
.\build.ps1 -ZigPath C:\Tools\zig\zig.exe
.\test.ps1
```

The shared source is found in the environment variable `TWENG_SHARED`, else in `sandbox\shared`, else in
`..\CNC3-TW_Engine_Improvements`. `build.ps1` writes `build\d3d9.dll`, the tests and `build\KWEngineSetup.exe`,
with a player package in `dist-dev\KWEngine-<version>\`; `-Release` also writes `dist\KWEngine-<version>\`, which is
never overwritten once it exists. `build\SOURCE.txt` names the shared-source commit. `test.ps1` checks that the
generated site header still matches the game file, then runs the whole shared test suite built for Kane's Wrath:
the engine tests run the game's own code in place against each replacement, and the installer scenarios run on
throw-away copies of a game folder.

| Path | What |
|---|---|
| `tools/port.py` | Finds the Kane's Wrath equivalent of a Tiberium Wars 1.9 code range and translates every address it uses. |
| `tools/gen_sites.py` | Writes `sites_tw19.h` and `sites_kw12.h` of the shared source from the address table and the two game files. |
| `docs/KW_SITES.md` | The Kane's Wrath 1.2 site map and the differences from Tiberium Wars found while porting. |
| `docs/NEUTRALITY_KW.md` | Why each switch changes no result on Kane's Wrath, and which test proves it. |
| `docs/DECISIONS.md` | Decisions specific to the Kane's Wrath edition. |
| `kits/release/KWEngine.ini`, `README-KWEngine.txt` | What the player package installs and reads. |

No game files are stored here.
