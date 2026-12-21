; Inno Setup installer for Tarjumaa Mujahid.
#define AppName "Tarjumaa Mujahid"
#ifndef AppVersion
  #define AppVersion "0.1.0"
#endif
[Setup]
AppId={{B6D5A6A2-34F9-4A0B-9D91-4E8E2F5F8B10}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=Zuldaan60
DefaultDirName={autopf}\Tarjumaa Mujahid
DefaultGroupName=Tarjumaa Mujahid
OutputDir=installer
OutputBaseFilename=Tarjumaa-Mujahid-Setup
ArchitecturesInstallIn64BitMode=x64
ArchitecturesAllowed=x64
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
UninstallDisplayIcon={app}\Tarjumaa-Mujahid.exe
SetupLogging=yes
[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional shortcuts:"; Flags: unchecked
[Files]
Source: "dist\Tarjumaa-Mujahid\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "models\afrinllb\ct2\*"; DestDir: "{app}\models\afrinllb\ct2"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "LICENSES\MODEL_NOTICE.md"; DestDir: "{app}\licenses"; Flags: ignoreversion
[Icons]
Name: "{group}\Tarjumaa Mujahid"; Filename: "{app}\Tarjumaa-Mujahid.exe"
Name: "{autodesktop}\Tarjumaa Mujahid"; Filename: "{app}\Tarjumaa-Mujahid.exe"; Tasks: desktopicon
[Run]
Filename: "{app}\Tarjumaa-Mujahid.exe"; Description: "Fur Tarjumaa Mujahid"; Flags: postinstall nowait skipifsilent
