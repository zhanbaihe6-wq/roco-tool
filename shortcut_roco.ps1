$desktop = [System.Environment]::GetFolderPath('Desktop')
$WScriptShell = New-Object -ComObject WScript.Shell
$Shortcut = $WScriptShell.CreateShortcut("$desktop\RocoHelper.lnk")
$Shortcut.TargetPath = 'D:\AstrBot\启动洛克辅助.bat'
$Shortcut.WorkingDirectory = 'D:\AstrBot'
$Shortcut.IconLocation = 'C:\Windows\System32\shell32.dll,24'
$Shortcut.Save()
Write-Host "Shortcut created on Desktop"
