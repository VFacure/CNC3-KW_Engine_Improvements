KWEngine 1.2.1 - engine improvements for Command & Conquer 3: Kane's Wrath 1.2 and 1.3
======================================================================================

WHAT IT IS
The Kane's Wrath edition of TWEngine: the same improvements, re-derived for the Kane's Wrath
executable. A small d3d9.dll placed beside the game executable (RetailExe\1.2\cnc3ep1.dat, and
RetailExe\1.3\cnc3ep1.dat for the 2025 update).
When the game starts it applies improvements in memory. It never changes the game executable, the
game data, saves or replays. It recognises Kane's Wrath 1.2 by its code, not by a file hash, so
every 1.2 copy works (retail, The First Decade, Origin/EA App, Steam, with or without the 4 GB
patch). On anything else it does nothing except pass Direct3D through, and its log says so.
It works with mods that use the stock 1.2 executable (it loads from RetailExe\1.2 for all of them).
Kane's Wrath 1.3 (the 2025 update in RetailExe\1.3) has a different code layout, so it gets its
own d3d9.dll with every improvement; the installer puts the right one into each folder it finds.
In the 1.3 folder it also adds dinput8.dll, the start-up fix (see STEAM START-UP FIX below).

THE IMPROVEMENTS (KWEngine.ini, section [Engine]; 1 = on, 0 = off)
  Enabled=1             Master switch. 0 turns every improvement below off (the profiler still
                        works), which is how you measure "before".
  FastRenderLock=1      The game wraps its Direct3D calls in a Windows kernel lock and pays a
                        system call for each of thousands of calls per frame. This swaps it for an
                        equivalent lock that stays in the program. Rendering only. Risk: low; it
                        behaves identically except if the game were already hung for 20 seconds.
  ParticleBucketScan=1  To refill each particle vertex buffer, the game rescanned every particle in
                        the scene, so the cost grew with the square of the number of particles.
                        This finds each buffer's particles through an index instead. The vertex data
                        and its order are identical (proven by tests running the game's own code).
                        Rendering only. Risk: low.
  PartitionPrefetch=1   Every "what is near this point" question of the simulation (splash damage,
                        area effects, AI scans) walks long lists of objects scattered in memory, and
                        the CPU waits for each one. This asks the CPU to fetch the next objects in
                        advance. The game's own code still does every step, in the same order, with
                        the same numbers (proven identical by tests on the game's own code).
                        Simulation-side, but it changes no result. Risk: low.
  FastBitFlags=1        The game describes units and states with sets of yes/no flags and tests them
                        constantly. Its tests used slow, old-style CPU string instructions; this
                        replaces six of them with modern vector instructions that give exactly the
                        same answers (checked on tens of thousands of inputs against the game's own
                        code). Kane's Wrath has a larger small flag set than Tiberium Wars (192 bits
                        instead of 160); the replacement follows it. Risk: low.
  FastConditionEvents=1 Each time a unit changes state, the game checks every scripted
                        "model condition" event to see which ones start now. This does the same
                        check, entry by entry in the same order, with the tests written inline
                        (proven identical by tests on the game's own code). Small gain. Risk: low.
  UpdatePrefetch=1      Every game tick the game looks at each unit's update schedule to see what is
                        due; the schedules are scattered in memory. This asks the CPU to fetch them a
                        few entries in advance. Same instructions on the same data. Small gain.
                        Risk: low.
  OrderIssueGuard=1     A crash guard, not a speed-up (added in 0.1.1). When the game hands out an order
                        to a group of units, a stock Kane's Wrath bug lets the order be cancelled or
                        deleted while the game is still walking its list of units; the game then reads
                        freed memory and crashes (this is what crashed the game when the free Nod
                        Offensive Crawler was chosen in Flaming Resonance). The guard notices that the
                        order is gone and ends that step safely. When it does not happen, the game runs
                        exactly the same code with the same results (proven by tests on the game's own
                        code). Each time it acts, KWEngine.log gets an "OrderIssueGuard:" line.
  ResearchClock=1       A display fix, not a speed-up (added in 1.1.0). A building that trains units and
                        also researches (the Hand of Nod, the Secret Shrine, or a mod's crawler) puts a
                        research into its unit queue, but the command bar only looked in its research
                        queue, so no clock and no dark overlay appeared over the tech while it researched.
                        The fix makes the command bar also look in the unit queue. It changes only what
                        the command bar draws: which queue a research or a unit goes into, the AI and the
                        game itself are untouched, so saves, replays and online games are not affected
                        (proven by tests on the game's own code). KWEngine.log gets one "ResearchClock:"
                        line the first time it shows such a clock.
  BroadphasePairHash=1  The collision check keeps a table of every pair of objects that are close to
                        each other. In a crowded late game that table is far too small for the number of
                        pairs, and looking pairs up in it took about a tenth of the game's busy thread.
                        This gives it more room. Same pairs, same collisions, same order (proven by tests
                        on the game's own code). Risk: low.
  AISpecialPowerThrottle=4
                        SINGLE PLAYER ONLY. In big late games the computer players spend about a
                        quarter of the game's time deciding whether to use their units' special
                        powers, and every check searches the map around the unit. With 4 they check
                        a quarter as often, so they use their powers a little less eagerly, up to a
                        few seconds later. This changes how the AI plays, so it switches itself off
                        in online and LAN games and when watching a replay. Values 1 to 16;
                        1 restores the original behaviour.
  AIBuffScanShare=15     SINGLE PLAYER ONLY. To decide where to cast an area buff, every unit of a computer
                        player that has one searches around all of that player's units, and nearly always
                        finds nothing. With this, when one unit finds nothing, the same player's other units
                        with that buff take that answer for 15 game frames (one second) instead of searching
                        again. Switches itself off online, in LAN games and in replays. 0 = off.
  PartitionQueryFast=1  The computer players ask the map "what is the closest unit within this range" many
                        times per second. This answers the same questions with less waiting on memory and
                        a faster queue. Same answers (proven by tests against the game's own code).
  D3DThread=0           EXPERIMENTAL, OFF by default. Hands the game's Direct3D drawing commands to a
                        second thread so the game's busy thread does not wait for the graphics runtime
                        and driver. The picture is the same (pixel for pixel in tests) and the game's
                        logic cannot be affected, but it has not been played yet. 2 = only count
                        Direct3D calls for the profiler report.
  RenderOncePerTick=0   EXPERIMENTAL, OFF by default. When the game cannot keep up, it draws one frame
                        per game tick instead of two, so the game itself runs faster while the frame
                        rate is lower; it never runs faster than normal speed. It acts only in
                        campaign and skirmish and switches itself off in LAN and online games.
Every switch that is on by default gives the game's exact results, except AISpecialPowerThrottle and
AIBuffScanShare. Those two change how the computer players play, so they only work in single player:
they switch themselves off in LAN and online games and while you watch a replay. A replay you record
with them on won't play back correctly (it stops early or goes its own way); set both to 0 before
recording a game you want to keep as a replay. Online play with friends who don't have KWEngine works.

CRASH REPORTS (KWEngine.ini, section [CrashReport]; on)
When the game crashes, KWEngine writes KWEngine_crash_<date>_<time>_<id>.txt beside cnc3ep1.dat (what
went wrong, at which address in which file, the call stack and the loaded DLLs) and a small .dmp file
for debuggers, then hands the crash to the game's own crash handling exactly as before. Nothing runs
while the game is healthy. Keep=10 keeps the last ten reports; MiniDump=0 skips the .dmp file.
The game's own "Out of memory" message is not a crash, so OutOfMemory=1 adds a report for it too
(KWEngine_crash_..._oom1.txt). The message then appears exactly as before.

PLUGINS FOR MODDERS (KWEngine.ini, section [Plugins])
Enabled=1 (the shipped setting) loads native plugin DLLs from RetailExe\1.2\KWEnginePlugins (no plugin is
shipped; with no such folder nothing happens); ModPlugins=0 by default, 1 also loads them
from the KWEnginePlugins folder of the mod you start. The plugin API is the TWEngine plugin API (SDK
folder); a plugin sees exe_kind 2 on Kane's Wrath 1.2 and 4 on 1.3 (1 and 3 on Tiberium Wars 1.9 and 1.10). Plugins can add new
functions to the game's Lua scripting but never replace the game's own. A plugin that changes the
simulation will desync online games unless every player has it. Only install plugins you trust.

PROFILER (KWEngine.ini, section [Profiler])
Enabled=1: it records nothing until you press Scroll Lock (a chime), and stops
by itself after 3 minutes or when you press Scroll Lock again. The report KWEngine_profile_<date>_<time>.txt
appears beside cnc3ep1.dat.

STEAM START-UP FIX (KWEngine.ini, section [Steam]; 1.3 only)
In some countries the 2025 update closes at start-up with "Failed to fetch Steam App Name!", with or
without KWEngine: the game asks the Steam store for its own name and gets no answer where the store
does not sell it. AppNameRegionFix=1 (default) makes that one request ask for the US entry and
changes nothing else; KWEngine_startup.log says when it did. 0 = off. If another mod already uses
dinput8.dll, the installer keeps it as dinput8_chained.dll and the fix loads it.

INSTALL / UNINSTALL
Close the game. Run KWEngineSetup.exe and press I to install or U to uninstall
(or: KWEngineSetup.exe install | uninstall | status, optionally --path "<Kane's Wrath folder>").
- Any Kane's Wrath executable installs; on a build it does not recognise it prints a note first.
  It refuses only a file that is not an executable, or the Tiberium Wars executable.
- 4 GB flag (optional): if your cnc3ep1.dat can use only 2 GB of memory, install asks whether to set the
  usual "4 GB patch" flag (or use: install --laa). Uninstall puts the original file back (checked byte
  for byte).
- An existing d3d9.dll (another wrapper such as ReShade, or the separate KWD3D12 package) is kept and
  loaded through KWEngine; uninstall puts it back exactly.
- An existing KWEngine.ini keeps your values; switches that are new in this version are added
  with their defaults.
- Uninstall restores every file it replaced and checks each one byte for byte.

KNOWN LIMITS
- Every improvement is verified with automated tests on the code of both Kane's Wrath executables
  and has been played in live games on 1.2 and 1.3. 1.3 cannot load saves made on 1.2.
- If 1.3 crashes as soon as a skirmish starts, with or without KWEngine, your
  CNC3EP1_english_1.3.SkuDef may still load an old mod (a line such as
  add-config Patch103\config.txt). Delete that line, or let Steam verify the game files. Please report crashes, missing or flickering particles, or any
  visual change.
