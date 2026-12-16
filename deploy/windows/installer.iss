#define MyAppName "Self-Service Printer Kiosk"
#define MyAppVersion "0.1.2"
#define MyAppPublisher "Self-Service Printer Kiosk"

[Setup]
AppId={{A73E61D2-8A72-4F18-9B36-71C9D44B2A10}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\SelfServicePrinterKiosk
DisableProgramGroupPage=yes
PrivilegesRequired=admin
ArchitecturesAllowed=x64
ArchitecturesInstallIn64BitMode=x64
OutputDir=..\..\dist
OutputBaseFilename=SelfServicePrinterKiosk-Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
Uninstallable=yes

[Files]
Source: "..\..\dist\Kiosk.msix"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\..\Kiosk-Certificate-2031.cer"; DestDir: "{app}"; Flags: ignoreversion

[Run]
Filename: "{sys}\WindowsPowerShell\v1.0\powershell.exe"; \
    Parameters: "-NoProfile -ExecutionPolicy Bypass -Command ""Import-Certificate -FilePath '{app}\Kiosk-Certificate-2031.cer' -CertStoreLocation 'Cert:\LocalMachine\TrustedPeople' | Out-Null"""; \
    StatusMsg: "Trusting application certificate..."; Flags: runhidden waituntilterminated

Filename: "{sys}\WindowsPowerShell\v1.0\powershell.exe"; \
    Parameters: "-NoProfile -ExecutionPolicy Bypass -Command ""Add-AppxPackage -Path '{app}\Kiosk.msix'"""; \
    StatusMsg: "Installing Self-Service Printer Kiosk..."; Flags: runhidden waituntilterminated

[UninstallRun]
Filename: "{sys}\WindowsPowerShell\v1.0\powershell.exe"; \
    Parameters: "-NoProfile -ExecutionPolicy Bypass -Command ""Get-AppxPackage -Name 'SelfServicePrinterKiosk' | Remove-AppxPackage"""; \
    Flags: runhidden waituntilterminated
