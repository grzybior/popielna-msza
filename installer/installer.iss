; Popielna Msza - instalator (Inno Setup 6). Budowany w CI:
;   ISCC.exe /DMyVersion=0.9.36 installer\installer.iss  ->  out\PopielnaMsza-Setup.exe
; Wejscie: katalog stage\ (zob. installer\stage.ps1): uzdoom + freedoom2.wad + popielna_msza.pk3 + launcher + ikona + PDF.
#ifndef MyVersion
  #define MyVersion "0.0.0"
#endif
#define MyName "Popielna Msza"
#define MyExe "PopielnaMsza.exe"

[Setup]
; stały identyfikator aplikacji - NIE ZMIENIAJ (po nim instalator rozpoznaje poprzednią instalację przy aktualizacji)
AppId={{9EDDF522-83F4-450D-817C-07D7FCE903F6}
AppName={#MyName}
AppVersion={#MyVersion}
AppVerName={#MyName} {#MyVersion}
AppPublisher=Popielna Msza
AppPublisherURL=https://github.com/grzybior/popielna-msza
AppSupportURL=https://github.com/grzybior/popielna-msza/issues
AppUpdatesURL=https://github.com/grzybior/popielna-msza/releases
VersionInfoVersion={#MyVersion}
DefaultDirName={localappdata}\Programs\{#MyName}
DefaultGroupName={#MyName}
DisableProgramGroupPage=yes
DisableDirPage=auto
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=..\out
OutputBaseFilename=PopielnaMsza-Setup
SetupIconFile=..\updater\PopielnaMsza.ico
UninstallDisplayIcon={app}\PopielnaMsza.ico
UninstallDisplayName={#MyName}
Compression=lzma2/fast
SolidCompression=no
WizardStyle=modern
CloseApplications=yes
CloseApplicationsFilter=*.exe
RestartApplications=no
UsePreviousAppDir=yes

[Languages]
Name: "polish"; MessagesFile: "compiler:Languages\Polish.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "..\stage\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion

[Icons]
Name: "{autoprograms}\{#MyName}"; Filename: "{app}\{#MyExe}"; WorkingDir: "{app}"; IconFilename: "{app}\PopielnaMsza.ico"
Name: "{autoprograms}\{#MyName} - instrukcja (PDF)"; Filename: "{app}\Popielna_Msza_instrukcja.pdf"
Name: "{autoprograms}\Odinstaluj {#MyName}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#MyName}"; Filename: "{app}\{#MyExe}"; WorkingDir: "{app}"; IconFilename: "{app}\PopielnaMsza.ico"; Tasks: desktopicon

[Run]
; po cichej aktualizacji z launchera (/LAUNCH=1) gra startuje sama; zwykla cicha instalacja (/VERYSILENT bez /LAUNCH) nic nie uruchamia
Filename: "{app}\{#MyExe}"; Parameters: "--no-update"; WorkingDir: "{app}"; Description: "Uruchom {#MyName}"; Flags: nowait postinstall; Check: ShouldLaunch

[Code]
function ShouldLaunch: Boolean;
begin
  Result := (not WizardSilent) or (ExpandConstant('{param:LAUNCH|0}') = '1');
end;
