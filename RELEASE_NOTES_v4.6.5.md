# Network Toolbox v4.6.5

## Win7 x86 fix
- Bundles the Universal CRT (KB2999226 x86 DLLs) inside the one-file executable.
- Fixes the startup error: `无法启动程序，因为计算机中丢失 api-ms-win-core-sysinfo-l1-2-0.dll`.
- Built with Python 3.8.10 x86, verified as PE i386 (32-bit) and with requireAdministrator manifest.

Also includes the auto-update fix from v4.6.3/v4.6.4: GitHub Release is checked first, the matching Windows architecture asset is selected, and SHA256 verification is mandatory.

## Assets and SHA256
- `NetworkToolbox_x64.exe` — Windows 10/11 x64: `392B006387224E29D75264BF9C4F48354AA81A7133756E0DDB2F9FE3AF3079E0`
- `NetworkToolbox_win7_x86.exe` — Windows 7 x86: `603417B305FABE0391959221AFFDE4FFF95635A909328092231BEE0E9F311C6E`
- `NetworkToolbox_win7_x64.exe` — Windows 7 x64: `C16B65066B8E619220C30E809B729E06D686088B351F46111B8346F5938FB843`

## Validation
- 418 smoke tests pass.
- Win7 x86 executable verified as PE i386 (0x014C), requireAdministrator manifest present, UCRT DLLs embedded in the PyInstaller archive.




