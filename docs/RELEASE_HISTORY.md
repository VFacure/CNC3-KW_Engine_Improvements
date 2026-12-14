# Release history

The notes of every public release, newest first. Only the newest release stays on the GitHub releases page.

## 1.2.0 (2026-12-14)

Big late-game battles run faster, and the 2025 update (1.3) gets the same improvements as 1.2. Until now 1.3 only got crash reports.

**Install**
1. Close the game.
2. Download `KWEngineSetup.exe` below.
3. Run it and press **I**. It finds both `RetailExe\1.2` and `RetailExe\1.3` and puts the right `d3d9.dll` into each. It replaces an older KWEngine. To uninstall, run it again and press **U**.

**What changed**
- Four late-game speed-ups from the Tiberium Wars edition: a bigger table for the collision check's nearby pairs, faster "closest object" searches, and two single-player AI switches (`AISpecialPowerThrottle`, `AIBuffScanShare`) that switch themselves off online, in LAN games and in replays. A replay recorded with the AI switches on won't play back correctly; set both to 0 if you want to keep one.
- In a 40-minute battle on 1.2 (Bordertown Beatdown, me and 7 Brutal AIs), the game ran at 18.6 fps instead of 14.2, and the simulation at 9.3 updates per second instead of 7.1. One run each on my PC (i7-7700, RX 580), single player.
- Kane's Wrath 1.3 gets every improvement. I haven't measured it: on my PC every new 1.3 skirmish crashes the moment it starts, with or without KWEngine, and 1.3 can't load saves made on 1.2. KWEngine loads on 1.3 and the menus work. If skirmishes run on your 1.3, please tell me how it goes.
- In some countries 1.3 closes at start-up with "Failed to fetch Steam App Name!", with or without KWEngine. The game asks the Steam store for its own name and gets no answer where the store doesn't sell it. The installer adds a small `dinput8.dll` to the 1.3 folder that asks for the US entry instead. It changes nothing else. `AppNameRegionFix=0` under `[Steam]` in `KWEngine.ini` turns it off.

`README-KWEngine.txt` explains every switch. The SDK zip has the plugin header and a sample plugin. `SHA256SUMS.txt` lists the checksums of the files below. The installer puts `d3d9.dll` SHA-256 `ccef05988ed8e35fe7b9fdf19b66686a41122094c25fe325f683c5a8f20158ff` into the 1.2 folder, and `d3d9.dll` `5a5ec4dc263e875475f9f156dc4abb76492848a2c62088479ed3523ef806013d` plus `dinput8.dll` `246a1b67a45f50d3ce115b6b9b798828d925a5ce4b37f0c5c2614d63489716db` into the 1.3 folder.

## 1.1.1 (2026-12-11), the first public release

Smoother big battles in Command & Conquer 3: Kane's Wrath, two stock bugs fixed, and every result unchanged.

KWEngine speeds up some of the slowest parts of the engine while the game runs: particle effects that slowed down as a match went on, a Windows lock paid thousands of times a frame, and simulation steps that waited on memory. Each improvement is proven to give the game's own answers, so saves, replays and online games are safe. It also fixes two bugs Kane's Wrath has always had: a crash when an order is cancelled while it is being handed to a group of units, and the missing research clock on buildings that both train and research. It writes a crash report if the game crashes, and gives modders native plugins and a profiler. Two experimental switches are off by default.

Works on Kane's Wrath 1.2 from any store. On the 2025 update (1.3) the improvements stay off and the game plays normally.

**Install**
1. Close the game.
2. Download `KWEngineSetup.exe` below.
3. Run it and press **I**. To uninstall, run it again and press **U**.

`README-KWEngine.txt` explains every switch. The SDK zip has the plugin header and a sample plugin. `SHA256SUMS.txt` lists the checksums, including the `d3d9.dll` inside the installer.
