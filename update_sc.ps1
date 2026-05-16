$d = [Environment]::GetFolderPath('Desktop')
$w = New-Object -ComObject WScript.Shell
$s = $w.CreateShortcut("$d\RocoHelper.lnk")
$s.TargetPath = 'D:\MyTools\洛克\启动洛克辅助.bat'
$s.WorkingDirectory = 'D:\MyTools\洛克'
$s.Save()
Write-Host 'Shortcut updated'
