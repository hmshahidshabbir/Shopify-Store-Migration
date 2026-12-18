# Shopify Store Migration - Windows installer
# Run from the extracted/cloned repository:
# powershell -ExecutionPolicy Bypass -File .\install.ps1

$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $MyInvocation.MyCommand.Path
$engine = Join-Path $repo "Shopify_Theme_Data_Importer.exe"
$python = Get-Command py -ErrorAction SilentlyContinue

if (-not (Test-Path $engine)) {
    throw "Shopify_Theme_Data_Importer.exe is missing from the repository folder."
}

if (-not $python) {
    $python = Get-Command python -ErrorAction SilentlyContinue
}
if (-not $python) {
    throw "Python 3.10+ is required to build the dashboard. Install Python from https://www.python.org/downloads/windows/ and enable Add Python to PATH, then run this installer again."
}

Write-Host "Building Shopify Importer dashboard..." -ForegroundColor Cyan
Push-Location $repo
try {
    if (Get-Command py -ErrorAction SilentlyContinue) {
        & py -3 -m pip install --upgrade pip
        if ($LASTEXITCODE -ne 0) { throw "pip upgrade failed." }
        & py -3 -m pip install -r requirements-build.txt
        if ($LASTEXITCODE -ne 0) { throw "Build dependencies installation failed." }
        & py -3 -m PyInstaller --noconfirm --clean --noconsole --onefile --name ImporterDashboard --icon icon.ico --add-data "index.html;." dashboard_server.py
    } else {
        & python -m pip install --upgrade pip
        if ($LASTEXITCODE -ne 0) { throw "pip upgrade failed." }
        & python -m pip install -r requirements-build.txt
        if ($LASTEXITCODE -ne 0) { throw "Build dependencies installation failed." }
        & python -m PyInstaller --noconfirm --clean --noconsole --onefile --name ImporterDashboard --icon icon.ico --add-data "index.html;." dashboard_server.py
    }
    if ($LASTEXITCODE -ne 0) { throw "Dashboard build failed." }

    $installDir = Join-Path $env:LOCALAPPDATA "Programs\ShopifyStoreMigration"
    New-Item -ItemType Directory -Force -Path $installDir | Out-Null
    Copy-Item (Join-Path $repo "dist\ImporterDashboard.exe") (Join-Path $installDir "ImporterDashboard.exe") -Force
    Copy-Item $engine (Join-Path $installDir "Shopify_Theme_Data_Importer.exe") -Force
    Copy-Item (Join-Path $repo "icon.ico") (Join-Path $installDir "icon.ico") -Force

    $desktop = [Environment]::GetFolderPath("Desktop")
    $programs = [Environment]::GetFolderPath("Programs")
    $shell = New-Object -ComObject WScript.Shell
    foreach ($shortcutPath in @(
        (Join-Path $desktop "Shopify Store Migration.lnk"),
        (Join-Path $programs "Shopify Store Migration.lnk")
    )) {
        $shortcut = $shell.CreateShortcut($shortcutPath)
        $shortcut.TargetPath = Join-Path $installDir "ImporterDashboard.exe"
        $shortcut.WorkingDirectory = $installDir
        $shortcut.IconLocation = (Join-Path $installDir "icon.ico")
        $shortcut.Description = "Shopify Store Migration"
        $shortcut.Save()
    }

    Write-Host ""
    Write-Host "Installation completed." -ForegroundColor Green
    Write-Host "Installed to: $installDir"
    Write-Host "Launch using the Desktop shortcut: Shopify Store Migration"
}
finally {
    Pop-Location
}
