$desktop = [System.Environment]::GetFolderPath('Desktop')
$ws = New-Object -ComObject WScript.Shell
$sc = $ws.CreateShortcut("$desktop\RocoHelper.lnk")
$sc.TargetPath = 'D:\MyTools\启动洛克辅助.bat'
$sc.WorkingDirectory = 'D:\MyTools'
$sc.Save()
Write-Host "Shortcut updated"
