# Creates "Shopify Importer" shortcuts on the Desktop and in the Start menu (target: ImporterDashboard.exe).
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$exe  = Join-Path $here "ImporterDashboard.exe"
$ico  = Join-Path $here "icon.ico"
if (-not (Test-Path $exe)) { Write-Host "ImporterDashboard.exe not found. Run build_exe.bat first."; exit 1 }
$ws = New-Object -ComObject WScript.Shell
function Make($path) {
  $s = $ws.CreateShortcut($path)
  $s.TargetPath = $exe
  $s.WorkingDirectory = $here
  $s.IconLocation = "$exe,0"
  $s.Description = "Shopify Importer Dashboard"
  $s.Save()
}
$name = "Shopify Importer.lnk"
Make (Join-Path ([Environment]::GetFolderPath("Desktop")) $name)
Make (Join-Path ([Environment]::GetFolderPath("Programs")) $name)
Write-Host "Done. Shortcuts created on the Desktop and in the Start menu."
