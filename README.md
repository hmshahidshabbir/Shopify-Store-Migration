<div align="center">

# Shopify Store Migration

**A local Windows desktop utility for moving supported data between Shopify stores.**

[![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6?logo=windows&logoColor=white)](#platform-support)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](#quick-install)
[![Shopify](https://img.shields.io/badge/Shopify-Admin%20API-7AB55C?logo=shopify&logoColor=white)](#migration-workflows)

[**Repository**](https://github.com/hmshahidshabbir/Shopify-Store-Migration) · [**Report an issue**](https://github.com/hmshahidshabbir/Shopify-Store-Migration/issues)

</div>

---

## Overview

Shopify Store Migration provides a local desktop dashboard for transferring supported Shopify data. It includes two workflows, a guided setup process, connection checks, import progress, and run reports.

> **Important:** This package supports Windows 10/11 (64-bit) only. The bundled migration engine is a Windows executable.

## Migration workflows

| Workflow | What it does |
|---|---|
| **Theme Demo → My Store** | Uses the demo-theme/storefront workflow already supported by the migration engine. |
| **Shopify Store → Shopify Store** | Migrates supported data between Shopify stores using Shopify Admin API credentials. |

## Features

- StoreBridge dashboard with two migration modes.
- Five-step guided workflow.
- Saved profiles for configuration such as store domains. Access tokens are not intended to be saved.
- Connection checks and pre-import counts.
- Import progress, run history, and reports supported by the dashboard.
- Light and dark themes.
- English and Urdu interface options.

## Platform support

**Windows 10/11 (64-bit) only for the complete application.**

The migration engine included in this repository is a Windows `.exe`. Although the dashboard source is Python, the bundled migration engine is not cross-platform. macOS and Linux are not supported by this package.

## Quick install

### Requirements

- Windows 10/11 (64-bit)
- Python 3.10 or newer
- Microsoft Edge WebView2 Runtime (may already be installed on your system)

### Install

1. Install [Python 3.10 or newer](https://www.python.org/downloads/windows/).
2. During Python setup, enable **Add Python to PATH**.
3. Download this repository as a ZIP and extract it, or clone it using Git.
4. Open PowerShell in the extracted repository folder.
5. Run:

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

```powershell
git clone https://github.com/hmshahidshabbir/Shopify-Store-Migration.git
cd Shopify-Store-Migration
Set-ExecutionPolicy -Scope Process Bypass
.\install.ps1
```

## Manual build

To build only the dashboard executable:

```powershell
.\build_exe.bat
```

This creates `ImporterDashboard.exe` in the repository folder. Keep it in the same directory as `Shopify_Theme_Data_Importer.exe`.

## Configuration and security

- Shopify credentials are entered locally in the desktop application.
- Saved profiles store configuration such as store domains; access tokens are not intended to be saved.
- Review the code and your own security requirements before using the application with production stores.
- Do not rename or separate `Shopify_Theme_Data_Importer.exe` from the dashboard installation. The dashboard launches this engine.
- Python is required on the developer/build machine. End users do not need Python after the dashboard has been built and installed.
- The Shopify API version can be overridden with the `SHOPIFY_API_VERSION` environment variable. The current default in the source is `2026-04`; check Shopify's currently supported API versions before changing it.
- Import coverage depends on the bundled migration engine and the access scopes granted to the Shopify app. Not every Shopify resource or private field is transferable.
- The bundled migration engine is included as a binary; its source code is not included in this repository.
- Only migrate stores and data when you have the store owner's authorization. Review Shopify's terms and API requirements before use.

## Repository structure

| File | Description |
|---|---|
| `dashboard_server.py` | Local dashboard server and desktop-window controller |
| `index.html` | StoreBridge dashboard interface |
| `Shopify_Theme_Data_Importer.exe` | Bundled migration engine |
| `build_exe.bat` | Builds the dashboard executable on Windows |
| `install.ps1` | Builds, installs, and creates shortcuts |
| `requirements-build.txt` | Python build dependencies |
| `icon.ico` | Application icon |

## Troubleshooting

| Problem | What to check |
|---|---|
| Dashboard does not start | Check `dashboard_error.log` next to the installed application. |
| Dashboard cannot launch the engine | Confirm both `.exe` files are installed in the same directory. |
| PowerShell blocks the installer | In the same PowerShell window, run `Set-ExecutionPolicy -Scope Process Bypass`, then retry `.\install.ps1`. |
| Python is not detected | Reinstall Python and enable **Add Python to PATH**. |
| Desktop window does not open | Install the [Microsoft Edge WebView2 Evergreen Runtime](https://developer.microsoft.com/microsoft-edge/webview2/). |

---

<div align="center">

**Built for Shopify store migration workflows.**

[View repository](https://github.com/hmshahidshabbir/Shopify-Store-Migration)

</div>
