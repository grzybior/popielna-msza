# Buduje katalog stage\ dla Inno Setup: pwsh installer\stage.ps1 -Version 0.9.36 -Dist dist
# Wymaga: dist\popielna_msza.pk3 i dist\Popielna_Msza_instrukcja.pdf (z joba ubuntu), internetu (UZDoom + Freedoom z GitHub).
param([Parameter(Mandatory)][string]$Version, [string]$Dist = 'dist')
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$root = Split-Path -Parent $PSScriptRoot
$stage = Join-Path $root 'stage'
Remove-Item $stage -Recurse -Force -ErrorAction SilentlyContinue
New-Item $stage -ItemType Directory | Out-Null
$tmp = Join-Path $root 'tmp_stage'
Remove-Item $tmp -Recurse -Force -ErrorAction SilentlyContinue
New-Item $tmp -ItemType Directory | Out-Null
$hdr = @{ 'User-Agent' = 'popielna-build' }
if ($env:GH_TOKEN) { $hdr['Authorization'] = "Bearer $env:GH_TOKEN" }

function Get-Asset($repo, $filter, $out) {
    $rel = Invoke-RestMethod "https://api.github.com/repos/$repo/releases/latest" -Headers $hdr
    $a = $rel.assets | Where-Object $filter | Select-Object -First 1
    if (-not $a) { throw "Brak pliku w $repo" }
    Write-Host "$repo -> $($a.name)"
    Invoke-WebRequest $a.browser_download_url -OutFile $out -Headers @{ 'User-Agent' = 'popielna-build' }
}

# UZDoom (Windows x64)
Get-Asset 'UZDoom/UZDoom' { $_.name -match 'windows' -and $_.name -match '\.zip$' -and $_.name -notmatch 'arm|pdb|debug' } "$tmp\uzdoom.zip"
Expand-Archive "$tmp\uzdoom.zip" "$tmp\uzdoom" -Force
$exe = Get-ChildItem "$tmp\uzdoom" -Recurse -Filter uzdoom.exe | Select-Object -First 1
if (-not $exe) { throw 'W archiwum UZDoom nie ma uzdoom.exe' }
Copy-Item (Join-Path $exe.DirectoryName '*') $stage -Recurse -Force

# Freedoom (IWAD + licencja)
Get-Asset 'freedoom/freedoom' { $_.name -match '^freedoom-[0-9.]+\.zip$' } "$tmp\freedoom.zip"
Expand-Archive "$tmp\freedoom.zip" "$tmp\freedoom" -Force
Get-ChildItem "$tmp\freedoom" -Recurse -Filter freedoom2.wad | Select-Object -First 1 | Copy-Item -Destination $stage
$lic = Get-ChildItem "$tmp\freedoom" -Recurse -Include COPYING.txt,CREDITS.txt | Select-Object -First 2
foreach ($f in $lic) { Copy-Item $f.FullName (Join-Path $stage ("Freedoom_" + $f.Name)) }

# gra, launcher, ikona, instrukcja, wersja
Copy-Item "$Dist\popielna_msza.pk3" $stage
Copy-Item "$Dist\Popielna_Msza_instrukcja.pdf" $stage
Copy-Item "$root\updater\PopielnaMsza.ico" $stage
Copy-Item "$root\updater\INSTRUKCJA.txt" $stage
Set-Content -Path (Join-Path $stage 'wersja.txt') -Value $Version -NoNewline -Encoding ASCII
$csc = Join-Path $env:windir 'Microsoft.NET\Framework64\v4.0.30319\csc.exe'
& $csc /nologo /target:winexe "/out:$stage\PopielnaMsza.exe" "/win32icon:$root\updater\PopielnaMsza.ico" /r:System.Windows.Forms.dll /r:System.Drawing.dll "$root\installer\Launcher.cs"
if ($LASTEXITCODE -ne 0) { throw 'Kompilacja launchera nie powiodla sie' }

foreach ($f in 'uzdoom.exe','freedoom2.wad','popielna_msza.pk3','PopielnaMsza.exe','PopielnaMsza.ico','wersja.txt') {
    if (-not (Test-Path (Join-Path $stage $f))) { throw "Brak $f w stage" }
}
Remove-Item $tmp -Recurse -Force
Write-Host "stage gotowy: $((Get-ChildItem $stage -Recurse -File | Measure-Object Length -Sum).Sum / 1MB) MB"
