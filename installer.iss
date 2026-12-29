; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{98CDE6E2-999C-538E-B891-661D84730692}
AppName=LED Card Table
AppVersion={#AppVersion}
AppVerName=LED Card Table {#AppVersion}
DefaultDirName={autopf}\LED Card Table
DefaultGroupName=LED Card Table
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDCardTableSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDCardTable.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries and games when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDCardTable\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Card Table"; Filename: "{app}\LEDCardTable.exe"
Name: "{autodesktop}\LED Card Table"; Filename: "{app}\LEDCardTable.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDCardTable.exe"; Description: "&Play LED Card Table now"; Flags: nowait postinstall skipifsilent
