# Re-render the launch video from this folder. Needs Python with Playwright and numpy, and ffmpeg.
# Usage: pwsh build.ps1          (uses the screenshots in shots/)
#        pwsh build.ps1 -Recapture   (first takes new screenshots with the repo's tools/media/capture.py)
# Output: ../brag.mp4 and ../brag.jpg. Work files (frames/, stills/, audio.wav) are git-ignored and deleted at the end.
param([switch]$Recapture)
$ErrorActionPreference = 'Stop'
$work = $PSScriptRoot
$out = Split-Path $work -Parent
$repo = Split-Path $out -Parent
Push-Location $work
if ($Recapture) { python (Join-Path $repo 'tools\media\capture.py') (Join-Path $work 'shots') }
python audio.py
python render.py frames
python render.py stills 6.6
# The poster is the settled end of scene 2. Put it in as frame 0, so every player shows it as the thumbnail.
Copy-Item stills\t_06.60.png frames\f_00000.png -Force
ffmpeg -y -loglevel error -framerate 30 -i frames\f_%05d.png -i audio.wav -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart (Join-Path $out 'brag.mp4')
ffmpeg -y -loglevel error -i stills\t_06.60.png -q:v 2 (Join-Path $out 'brag.jpg')
Remove-Item -Recurse -Force frames, stills
Remove-Item audio.wav
Pop-Location
'DONE'
