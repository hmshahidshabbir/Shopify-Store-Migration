# Shopify Store Migration

A local Windows desktop utility for moving supported Shopify data between stores, with two workflows:

1. **Theme Demo → My Store** — use the demo-theme/storefront workflow already supported by the migration engine.
2. **Shopify Store → Shopify Store** — migrate supported data using Shopify Admin API credentials.

The desktop dashboard is a local interface. Shopify credentials are entered locally; review the code and your own security requirements before using it with production stores.

## Features

- StoreBridge dashboard UI with two migration modes.
- Five-step guided workflow.
- Saved profiles store configuration such as store domains; access tokens are not intended to be saved.
- Connection checks and pre-import counts.
- Import progress, run history and reports supported by the dashboard.
- Light/dark theme and English/Urdu interface options.

## Platform support

**Windows 10/11 (64-bit) only for the complete application.**

The migration engine included in this repository is a Windows `.exe`. The dashboard source is Python, but that does not make the bundled migration engine cross-platform. macOS and Linux are not supported by this package.

## Quick install (Windows)

1. Install Python 3.10 or newer from [python.org](https://www.python.org/downloads/windows/). During setup, enable **Add Python to PATH**.
2. Download this repository as a ZIP and extract it, or clone it with Git.
3. Open PowerShell in the extracted repository folder.
4. Run:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\install.ps1
```

The installer builds the dashboard, installs both executables under:

```text
%LOCALAPPDATA%\Programs\ShopifyStoreMigration
```

It also creates Desktop and Start Menu shortcuts.

### Clone and install

Replace `YOUR-USERNAME` with the GitHub account that hosts this repository:

```powershell
git clone https://github.com/YOUR-USERNAME/Shopify-Store-Migration.git
cd Shopify-Store-Migration
Set-ExecutionPolicy -Scope Process Bypass
.\install.ps1
```

## Manual build

If you only want to build the dashboard executable:

```powershell
.\build_exe.bat
```

This creates `ImporterDashboard.exe` in the repository folder. Keep it alongside `Shopify_Theme_Data_Importer.exe`.

## Important notes

- Do not rename or separate `Shopify_Theme_Data_Importer.exe` from the dashboard installation. The dashboard launches this engine.
- Python is required on the developer/build machine. End users do not need Python after the dashboard has been built and installed.
- Microsoft Edge WebView2 Runtime may be required by `pywebview`. Most supported Windows 10/11 systems already have it; if the window does not open, install the [Evergreen WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/).
- The Shopify API version can be overridden with the `SHOPIFY_API_VERSION` environment variable. The current default in the source is `2026-04`; check Shopify's current supported API versions before changing it.
- Import coverage depends on the bundled migration engine and the access scopes granted to the Shopify app. Not every Shopify resource or private field is transferable.
- The bundled migration engine is included as a binary. Its source code is not included in this repository.
- Review Shopify's terms, API requirements, and the source store owner's authorization before migrating data.

## Repository contents

| File | Purpose |
|---|---|
| `dashboard_server.py` | Local dashboard server and desktop-window controller |
| `index.html` | StoreBridge dashboard UI |
| `Shopify_Theme_Data_Importer.exe` | Existing migration engine |
| `build_exe.bat` | Build dashboard executable on Windows |
| `install.ps1` | Build, install and create shortcuts |
| `requirements-build.txt` | Python build dependencies |
| `icon.ico` | Application icon |

## Troubleshooting

- Check `dashboard_error.log` next to the installed application if the dashboard fails to start.
- Confirm both `.exe` files are installed in the same directory.
- If PowerShell blocks the script, run `Set-ExecutionPolicy -Scope Process Bypass` in the same PowerShell window, then retry.
- If Python is not detected, reinstall Python and enable **Add Python to PATH**.
