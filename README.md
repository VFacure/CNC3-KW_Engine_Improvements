# Engine Improvements for C&C 3: Kane's Wrath (KWEngine)

KWEngine is a `d3d9.dll` that sits beside the game and speeds up some of the slowest parts of the Kane's Wrath
engine while it runs. It's made for big late-game skirmishes against several computer players, where the game
usually crawls. It also fixes two bugs the game has always had, writes a crash report when the game crashes, and the
installer can set the 4 GB memory flag for you.

In my heaviest Kane's Wrath test, a 40-minute battle with 7 Brutal AIs, the game ran about 30 % faster with it. It
works on 1.2 and on the 2025 update (1.3), and with mods that run on either.

Two of its speed-ups change how the computer players behave, so they only work in single player. They switch
themselves off online, in LAN games and in replays. Everything else gives the game's exact results.

## Supported versions

- Kane's Wrath 1.2 from any store (retail, The First Decade, Origin and the EA app, Steam), with or without the 4 GB
  patch: everything. Most mods run on 1.2.
- The 2025 update (1.3), the default on Steam and the EA app: everything.

Steam keeps each version in its own folder (`RetailExe\1.2`, `RetailExe\1.3`). The installer finds both and puts the
right `d3d9.dll` into each. Any other version installs too, but the speed-ups stay off on it (`KWEngine.log` says so).

- Playing **Tiberium Wars**? Get [Engine Improvements for Tiberium Wars](https://github.com/VFacure/CNC3-TW_Engine_Improvements).

## Evidence

I loaded the same saved battle (Bordertown Beatdown, me and 7 Brutal AIs all on one team, 40 minutes in) and recorded
360 seconds with the built-in profiler, at 2560x1080 on an i7-7700 with an RX 580.

| Setup | fps | Simulation updates per second |
|---|---|---|
| 1.2 without KWEngine | 14.2 | 7.1 |
| 1.2 with KWEngine | 18.6 | 9.3 |
| 1.3 without KWEngine (26 minutes in) | 22.2 | 11.0 |
| 1.3 with KWEngine (26 minutes in) | 25.1 | 12.6 |

One run each on my one PC, in single player, so take it as my number and not a promise. 1.3 can't load a 1.2 save,
so it has its own, saved earlier in the battle; the gain is smaller there because the game wasn't crawling yet. Part
of the gain comes from the two single-player AI switches. Small games and 1v1s gain much less.

The full tables are in the Tiberium Wars repository's
[`docs/BENCHMARKS.md`](https://github.com/VFacure/CNC3-TW_Engine_Improvements/blob/main/docs/BENCHMARKS.md).

## What it fixes

- **A crash when orders vanish mid-command.** The game could crash when an order was cancelled while it was still
  being handed to a group of units; choosing the free Nod Offensive Crawler in Flaming Resonance was one way to hit
  it. A guard now ends that step safely.
- **The missing research clock.** Buildings that train units and also research (the Hand of Nod, the Secret
  Shrine, a mod's crawler) never showed the clock and dark overlay on the tech being researched. Now they do.

If the game crashes, KWEngine writes a short report (what failed, where, and which DLLs were loaded) beside the game,
so you can tell whether the game, a mod or a driver was at fault.

## Install

1. Close the game.
2. Download `KWEngineSetup.exe` from [Releases](https://github.com/VFacure/CNC3-KW_Engine_Improvements/releases/latest).
3. Run it and press **I** to install. If it doesn't find your game, run
   `KWEngineSetup.exe install --path "<game folder>"`.
4. If the game can only use 2 GB of memory, the installer asks whether to set the 4 GB flag (or pass `--laa`).

To uninstall, close the game, run `KWEngineSetup.exe` and press **U**. It puts back every file it replaced, including
the original game executable if it set the 4 GB flag. It never touches your saves, replays or game data.

An existing `d3d9.dll`, such as the [Direct3D 12 package](https://github.com/VFacure/CNC3-KW_D3D12), is kept and
loaded through KWEngine.

### 1.3 crashes as soon as a skirmish starts

That happens with or without KWEngine if your 1.3 configuration still loads an old mod. Open
`CNC3EP1_english_1.3.SkuDef` in the game folder with Notepad and look for a line that isn't stock, such as
`add-config Patch103\config.txt`. Delete it (keep the file otherwise as it is) and start the game again. Steam's
"Verify integrity of game files" may also put the stock file back.

### "Failed to fetch Steam App Name!"

In some countries the 2025 update closes right at start-up with this message, with or without KWEngine. The game
asks the Steam store for its own name, and where the store doesn't sell the game it gets no answer. For 1.3 the
installer also adds a small `dinput8.dll` that asks the store for the US entry instead. It changes nothing else
and logs what it did in `KWEngine_startup.log`. To turn it off, set `AppNameRegionFix=0` under `[Steam]` in
`KWEngine.ini`. If another mod already uses `dinput8.dll`, the installer keeps it and loads it through the fix.

## Single player and replays

`AISpecialPowerThrottle` (default 4) makes the computer players check whether to use their units' special powers a
quarter as often, so they use them a little less eagerly. `AIBuffScanShare` lets a computer player's units share one
"nowhere to cast this buff" answer for a second instead of each searching the map. Both act only in single player.

A replay you record with them on won't play back correctly. If you want to keep a replay, set both to 0 in
`KWEngine.ini` before the game. `AISpecialPowerThrottle` takes 1 to 16; 1 restores the original behaviour.

Online play with friends who don't have KWEngine works: the switches that stay on there give the game's own results.

Two experimental switches (a second drawing thread, and drawing one frame per tick when the game falls behind) are
off by default. Leave them off unless you want to try them.

Goes well with [Minimap Rotator](https://github.com/VFacure/CNC3-KW_Minimap_Rotator),
[Zoom Limit Remover](https://github.com/VFacure/CNC3-KW_Zoom_LimitRemover) and
[Bypass Global Conquest](https://github.com/VFacure/CNC3-KW_BypassGlobalConquest).

Every switch is in `KWEngine.ini` beside the game, explained line by line in `README-KWEngine.txt`.

## Credits

- Hooks by [MinHook](https://github.com/TsudaKageyu/minhook) (Tsuda Kageyu, BSD licence).
- Command & Conquer 3 is a trademark of Electronic Arts. This mod is not affiliated with or endorsed by EA.

---

## For modders / building from source

### What the DLL does

`d3d9.dll` loads beside `cnc3ep1.dat` (in `RetailExe\1.2` or `RetailExe\1.3`) as a Direct3D 9 proxy. It forwards Direct3D to Windows
(or to the next wrapper in the chain) and installs its improvements in memory with MinHook. It never writes the game
executable, the `.big` archives, saves or replays. It runs no background service and contains no network code. Its
only file output is `KWEngine.log`, the crash reports, and profiler reports when you ask for one.

It recognises Kane's Wrath 1.2 and 1.3 by their code layout, not by a file hash. The two builds get separate DLLs
(1.3 is the same code relinked in a different order, so every address differs). Each improvement checks the bytes it patches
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
and byte check is in its `src/sites_kw12.h` and `src/sites_kw13.h`, generated by `tools/gen_sites.py` in this repository from the game
files. `build.ps1 -Build all` (the default) builds both DLLs; the installer carries the 1.3 one and the
start-up fix (`dinput8.dll`) for the 1.3 folder.

On Windows, with [Zig 0.13.0](https://ziglang.org/download/0.13.0/) and Python 3:

```powershell
git clone https://github.com/VFacure/CNC3-TW_Engine_Improvements      # beside this folder
copy "<game folder>\RetailExe\1.2\cnc3ep1.dat" sandbox\exe\           # read by the tests, never run
copy "<game folder>\RetailExe\1.3\cnc3ep1.dat" sandbox\exe13\         # the same for the 1.3 tests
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
| `tools/gen_sites.py` | Writes the four `sites_*.h` headers of the shared source (TW 1.9, TW 1.10, KW 1.2, KW 1.3) from the address tables and the game files. |
| `docs/KW_SITES.md` | The Kane's Wrath 1.2 and 1.3 site maps and the differences from Tiberium Wars found while porting. |
| `docs/NEUTRALITY_KW.md` | Why each switch changes no result on Kane's Wrath, and which test proves it. |
| `docs/DECISIONS.md` | Decisions specific to the Kane's Wrath edition. |
| `kits/release/KWEngine.ini`, `README-KWEngine.txt` | What the player package installs and reads. |

No game files are stored here.
