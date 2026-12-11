<# Runs the headless KWEngine tests (build first with build.ps1): the shared test suite of
   ..\CNC3-TW_Engine_Improvements built for Kane's Wrath 1.2, the engine tests on sandbox\exe\cnc3ep1.dat,
   the installer scenarios, and a check that the generated KW site header matches the engine image.
   Exit code 0 = all passed. #>
$ErrorActionPreference = 'Stop'
# The shared source: env TWENG_SHARED, else sandbox\shared (a git worktree of the shared repository's main
# branch, used while ..\CNC3-TW_Engine_Improvements has its released TW branch checked out), else that folder.
$shared = if ($env:TWENG_SHARED) { $env:TWENG_SHARED } elseif (Test-Path (Join-Path $PSScriptRoot 'sandbox\shared\src\game.h')) { Join-Path $PSScriptRoot 'sandbox\shared' } else { Join-Path $PSScriptRoot '..\CNC3-TW_Engine_Improvements' }
$env:TWENG_SHARED = (Resolve-Path -LiteralPath $shared).Path
Write-Host '== gen_sites.py --check'
& python (Join-Path $PSScriptRoot 'tools\gen_sites.py') --check
if ($LASTEXITCODE -ne 0) { Write-Host 'site headers are stale: run python tools\gen_sites.py'; exit 1 }
& (Join-Path $shared 'test.ps1') -Game KW -ProjectRoot $PSScriptRoot
exit $LASTEXITCODE
