# Popielna Msza - aktualizacja i start (Windows)
param([Parameter(ValueFromRemainingArguments=$true)]$Extra)
$dir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $dir
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$ProgressPreference = 'SilentlyContinue'
$base = (Get-Content serwer.txt -Raw).Trim()
$pk3 = Join-Path $dir 'popielna_msza.pk3'
function Get-Asset($repo, $filter) {
    $rel = Invoke-RestMethod "https://api.github.com/repos/$repo/releases/latest" -UseBasicParsing
    $a = $rel.assets | Where-Object $filter | Select-Object -First 1
    if (-not $a) { throw "Nie znaleziono pliku w $repo" }
    Invoke-WebRequest $a.browser_download_url -OutFile pobrane.zip -UseBasicParsing
    Remove-Item rozpakowane -Recurse -Force -ErrorAction SilentlyContinue
    Expand-Archive pobrane.zip rozpakowane -Force
}
# pierwsze uruchomienie: UZDoom i Freedoom
try {
    if (-not (Test-Path uzdoom.exe)) {
        Write-Host "Pobieram UZDoom..."
        Get-Asset 'UZDoom/UZDoom' { $_.name -match 'windows' -and $_.name -match '\.zip$' -and $_.name -notmatch 'arm|pdb|debug' }
        $exe = Get-ChildItem rozpakowane -Recurse -Filter uzdoom.exe | Select-Object -First 1
        Copy-Item (Join-Path $exe.DirectoryName '*') $dir -Recurse -Force
    }
    if (-not (Test-Path freedoom2.wad)) {
        Write-Host "Pobieram Freedoom..."
        Get-Asset 'freedoom/freedoom' { $_.name -match '^freedoom-[0-9.]+\.zip$' }
        Get-ChildItem rozpakowane -Recurse -Filter freedoom2.wad | Copy-Item -Destination $dir
    }
} catch { Write-Host "Blad pobierania: $_" }
Remove-Item pobrane.zip, rozpakowane -Recurse -Force -ErrorAction SilentlyContinue

# skrót na pulpicie z ikoną gry (raz)
try {
    $lnk = Join-Path ([Environment]::GetFolderPath('Desktop')) 'Popielna Msza.lnk'
    if ((Test-Path 'PopielnaMsza.ico') -and -not (Test-Path $lnk)) {
        $ws = New-Object -ComObject WScript.Shell
        $sc = $ws.CreateShortcut($lnk)
        $sc.TargetPath = Join-Path $dir 'PopielnaMsza_Windows.bat'
        $sc.WorkingDirectory = $dir
        $sc.IconLocation = (Join-Path $dir 'PopielnaMsza.ico')
        $sc.WindowStyle = 7
        $sc.Save()
    }
} catch { }
try {
    Invoke-WebRequest "$base/version.txt" -OutFile version.tmp -UseBasicParsing -TimeoutSec 20
    $ver, $sum = (Get-Content version.tmp -Raw).Trim() -split '\s+'
    if (-not (Test-Path $pk3) -or (Get-FileHash $pk3).Hash -ne $sum) {
        Write-Host "Pobieram wersje $ver..."
        Invoke-WebRequest "$base/popielna_msza.pk3" -OutFile "$pk3.new" -UseBasicParsing
        if ((Get-FileHash "$pk3.new").Hash -eq $sum) { Move-Item "$pk3.new" $pk3 -Force }
    }
} catch { Write-Host "Brak polaczenia z serwerem - uruchamiam zainstalowana wersje." }
try {
    if (-not (Test-Path 'Popielna_Msza_instrukcja.pdf') -or ($script:ver -and $script:ver -ne (Get-Content wersja_pdf.txt -ErrorAction SilentlyContinue))) {
        Invoke-WebRequest "$base/Popielna_Msza_instrukcja.pdf" -OutFile instrukcja.tmp -UseBasicParsing -TimeoutSec 60
        Move-Item instrukcja.tmp 'Popielna_Msza_instrukcja.pdf' -Force
        if ($script:ver) { Set-Content wersja_pdf.txt $script:ver }
    }
} catch { }
Remove-Item instrukcja.tmp -ErrorAction SilentlyContinue
Remove-Item version.tmp, "$pk3.new" -ErrorAction SilentlyContinue
if ((Test-Path uzdoom.exe) -and (Test-Path freedoom2.wad) -and (Test-Path $pk3)) {
    $args2 = @('-iwad','freedoom2.wad','-file','popielna_msza.pk3')
    foreach ($x in @($Extra)) { if ($x) { $args2 += [string]$x } }
    Start-Process .\uzdoom.exe -ArgumentList $args2
} else { Write-Host "Brakuje uzdoom.exe, freedoom2.wad lub pliku gry."; Read-Host "Enter" }
