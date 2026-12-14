# Release history

The notes of every public release, newest first. Only the newest release stays on the GitHub releases page.

## 1.1.1 (2026-12-11), the first public release

Smoother big battles in Command & Conquer 3: Kane's Wrath, two stock bugs fixed, and every result unchanged.

KWEngine speeds up some of the slowest parts of the engine while the game runs: particle effects that slowed down as a match went on, a Windows lock paid thousands of times a frame, and simulation steps that waited on memory. Each improvement is proven to give the game's own answers, so saves, replays and online games are safe. It also fixes two bugs Kane's Wrath has always had: a crash when an order is cancelled while it is being handed to a group of units, and the missing research clock on buildings that both train and research. It writes a crash report if the game crashes, and gives modders native plugins and a profiler. Two experimental switches are off by default.

Works on Kane's Wrath 1.2 from any store. On the 2025 update (1.3) the improvements stay off and the game plays normally.

**Install**
1. Close the game.
2. Download `KWEngineSetup.exe` below.
3. Run it and press **I**. To uninstall, run it again and press **U**.

`README-KWEngine.txt` explains every switch. The SDK zip has the plugin header and a sample plugin. `SHA256SUMS.txt` lists the checksums, including the `d3d9.dll` inside the installer.
