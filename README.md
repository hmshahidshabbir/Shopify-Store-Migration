
<div align="center">

# Shopify Store Migration

### Import Shopify demo content and move store data without repetitive manual work.

A Windows desktop application for Shopify developers, freelancers and agencies. Import supported products, images, collections and blog content from accessible Shopify theme demos or migrate data between Shopify stores.

**Choose a source. Connect your store. Select what to import. Start the migration.**

<p>
  <img src="https://img.shields.io/badge/Shopify-Store%20Migration-7AB55C?style=for-the-badge&logo=shopify&logoColor=white" alt="Shopify Store Migration">
  <img src="https://img.shields.io/badge/Windows-10%20%2F%2011-0078D4?style=for-the-badge&logo=windows&logoColor=white" alt="Windows 10 and 11">
  <img src="https://img.shields.io/badge/Desktop%20Application-StoreBridge-087F6E?style=for-the-badge" alt="StoreBridge Desktop Application">
  <img src="https://img.shields.io/badge/Interface-English%20%2F%20Urdu-orange?style=for-the-badge" alt="English and Urdu">
</p>

[Quick Start](#quick-start) · [Screenshots](#screenshots) · [How It Works](#how-it-works) · [Features](#features)

</div>

---

## What is Shopify Store Migration?

Shopify Store Migration is a Windows desktop tool that helps developers transfer supported store content into Shopify without manually recreating every product, image, collection or blog post.

It supports two migration workflows:

1. **Shopify Theme Demo to My Store** — import supported content from an accessible Shopify theme demo into your own Shopify store.
2. **Shopify Store to Shopify Store** — transfer supported resources directly between two Shopify stores using Shopify Admin API credentials.

The application provides a guided interface for configuring stores, selecting import options, monitoring progress and reviewing migration results.

It is designed for Shopify developers and agencies that regularly set up stores for clients, work with premium Shopify themes or manage multiple stores with similar catalogues.

## Why use this tool?

Setting up a Shopify store from a premium theme demo often involves repetitive work.

After installing a theme, developers may need to manually add demo products, upload product images, recreate collections, copy descriptions and configure blog content.

This becomes even more time-consuming when the same process needs to be repeated for several client stores.

Shopify Store Migration automates the supported data-transfer work so developers can spend less time entering content and more time working on store design, customization and client requirements.

### From theme demo to Shopify store

<div align="center">

<table>
<tr>
<td align="center" width="28%">

**SOURCE**

Shopify Theme Demo

ThemeForest · Envato · Other providers

</td>
<td align="center" width="12%">

### →

</td>
<td align="center" width="32%">

**MIGRATION TOOL**

StoreBridge

Connect · Check · Select · Import

</td>
<td align="center" width="12%">

### →

</td>
<td align="center" width="16%">

**DESTINATION**

Your Shopify Store

</td>
</tr>
</table>

**One guided workflow instead of hours of repetitive manual setup.**

</div>

Actual migration time depends on the amount of content, source storefront availability, network speed, Shopify API limits and the resources being imported.

## Two Supported Migration Workflows

### 1. Shopify Theme Demo to My Store

Import supported demo content from an accessible Shopify theme demo into your own Shopify store.

This workflow is useful when you purchase a Shopify theme from marketplaces such as [ThemeForest](https://themeforest.net/) or [Envato](https://elements.envato.com/) and want to populate your store with the available demo products and content.

The migration process:

1. Create or open the Shopify store you control.
2. Install the theme and make its demo storefront available through the supported workflow.
3. Enter the demo storefront URL and any required demo password.
4. Connect your destination Shopify store using the required Admin API credentials.
5. Select the content you want to import.
6. Start the migration and monitor its progress.

Supported demo content may include:

- Product information
- Product images
- Collections
- Blog content
- Other supported storefront data and assets

The goal is to reduce the manual work involved in recreating an accessible theme demo in your own Shopify store.

### 2. Shopify Store to Shopify Store Migration

Transfer supported data directly from one Shopify store to another.

Connect both stores using Shopify Admin API credentials. The migration engine checks the connections and transfers the resources supported by the importer and permitted by the granted API scopes.

This workflow is useful when:

- Moving a client's catalogue to another Shopify store.
- Reusing product and collection data across multiple client stores.
- Setting up several Shopify stores with similar catalogues.
- Reducing repetitive product entry and image uploads.
- Moving supported store content between development and production stores.

## Screenshots

The following screenshots show the actual StoreBridge desktop application.

<table>
<tr>
<td colspan="2" align="center">
<strong>Migration Dashboard — Progress, Counters and Controls</strong><br>
<img src="docs/screenshots/run-overview.png" alt="Shopify migration dashboard showing migration progress, created, skipped and failed counters" width="100%">
</td>
</tr>
<tr>
<td width="50%" align="center">
<strong>Choose Migration Workflow</strong><br>
<img src="docs/screenshots/workflow.png" alt="Shopify Store Migration workflow selection screen" width="100%">
</td>
<td width="50%" align="center">
<strong>Enter Theme Demo Details</strong><br>
<img src="docs/screenshots/demo-store.png" alt="Shopify theme demo storefront URL and password configuration" width="100%">
</td>
</tr>
<tr>
<td width="50%" align="center">
<strong>Connect Destination Shopify Store</strong><br>
<img src="docs/screenshots/destination.png" alt="Shopify destination store domain and Admin API credentials configuration" width="100%">
</td>
<td width="50%" align="center">
<strong>Select Data to Import</strong><br>
<img src="docs/screenshots/options.png" alt="Shopify import options for products, collections, images and blog content" width="100%">
</td>
</tr>
</table>

## Features

### Guided Shopify migration

A five-step interface guides users through migration mode, source details, destination connection, import options and migration execution.

### Shopify product and image importing

Transfer supported product information and associated images from an accessible source.

### Collection migration

Import supported Shopify collection data without manually recreating every collection.

### Blog content migration

Transfer supported blog content using the available importer functionality.

### Store connection checks

Test destination connectivity before starting the migration.

### Import selection

Choose from the import options available in the dashboard instead of running every operation manually.

### Migration progress and logs

Monitor migration progress, elapsed time and created, skipped and failed counters estimated from importer logs.

### Saved store profiles

Save reusable configuration such as store domains for future migration sessions.

### Migration history and reports

Review previous migration runs and reports where supported.

### English and Urdu interface

Switch between the available dashboard languages.

### Light and dark appearance

Choose the dashboard appearance you prefer.

## How It Works

```mermaid
flowchart TD
    A["Open Shopify Store Migration"] --> B{"Choose Migration Type"}

    B --> C["Theme Demo to My Store"]
    B --> D["Shopify Store to Shopify Store"]

    C --> E["Enter Demo Storefront Details"]
    D --> F["Connect Source Shopify Store"]

    E --> G["Connect Destination Store"]
    F --> G

    G --> H["Check Connection and Available Data"]
    H --> I["Select Import Options"]
    I --> J["Start Migration"]
    J --> K["Monitor Progress and Logs"]
    K --> L["Review Migration Results"]
```

The user provides store details and credentials, selects the data and starts the migration. The bundled migration engine handles the supported transfer operations.

## Quick Start

Shopify Store Migration is currently packaged for Windows 10 and Windows 11 (64-bit).

### System Requirements

| Requirement | Details |
|---|---|
| Operating System | Windows 10 / 11 (64-bit) |
| Python | 3.10 or newer for installation/build |
| Git | Required for cloning the repository |
| PowerShell | Required to run the installer |
| Microsoft Edge WebView2 | Required for desktop interface rendering |
| Internet | Required for downloading dependencies and accessing Shopify |

The migration engine included in this repository is a Windows executable. This package does not support macOS or Linux.

### Step 1 — Open Command Prompt

1. Press `Windows + R`.
2. Type `cmd`.
3. Press Enter.

### Step 2 — Check Required Software

Check whether Windows Package Manager is available:

```cmd
winget --version
```

If `winget` is unavailable, install or update **App Installer** through the Microsoft Store.

Check Git:

```cmd
where git
```

If Git is missing, install it:

```cmd
winget install --id Git.Git -e --source winget
```

Check Python:

```cmd
where py
```

If Python is missing, install it:

```cmd
winget install --id Python.Python.3.12 -e --source winget
```

Install Microsoft Edge WebView2 Runtime if it is not already installed:

```cmd
winget install --id Microsoft.EdgeWebView2Runtime -e --source winget
```

For manual Python installation, download it from:

[Download Python for Windows](https://www.python.org/downloads/windows/)

During installation, enable **Add Python to PATH**.

If Git or Python was installed, close Command Prompt and open it again.

### Step 3 — Verify Dependencies

Run these commands:

```cmd
git --version
py --version
py -m pip --version
powershell -NoProfile -Command "$PSVersionTable.PSVersion"
```

Make sure Python is version 3.10 or newer.

### Step 4 — Download the Project

Open Command Prompt and run:

```cmd
cd /d "%USERPROFILE%\Desktop"

git clone https://github.com/hmshahidshabbir/Shopify-Store-Migration.git

cd Shopify-Store-Migration
```

Alternatively, download the ZIP archive from the [GitHub repository](https://github.com/hmshahidshabbir/Shopify-Store-Migration), extract it and open Command Prompt inside the extracted project folder.

### Step 5 — Install the Application

Make sure Command Prompt is open inside the project folder.

Run:

```cmd
powershell -NoProfile -ExecutionPolicy Bypass -File ".\install.ps1"
```

The installer prepares the dashboard build environment, installs the required Python build dependencies, builds the desktop dashboard and installs the application.

Installation directory:

```text
%LOCALAPPDATA%\Programs\ShopifyStoreMigration
```

The installer also creates Desktop and Start Menu shortcuts.

Wait for the installer to finish successfully.

### Step 6 — Launch Shopify Store Migration

Open **Shopify Store Migration** from:

- Your Windows Desktop shortcut.
- The Windows Start Menu.

Connect your Shopify stores, enter the required credentials, choose what to import and start your migration.

## Manual Build

Developers who want to build the dashboard executable separately can run:

```cmd
build_exe.bat
```

This creates:

```text
ImporterDashboard.exe
```

in the repository folder.

Keep `ImporterDashboard.exe` alongside `Shopify_Theme_Data_Importer.exe`. The dashboard launches the bundled migration engine.

## Repository Structure

```text
Shopify-Store-Migration/
│
├── dashboard_server.py
├── index.html
├── Shopify_Theme_Data_Importer.exe
├── build_exe.bat
├── install.ps1
├── install_shortcuts.bat
├── install_shortcuts.ps1
├── requirements-build.txt
├── icon.ico
├── SECURITY.md
│
└── docs/
    └── screenshots/
        ├── run-overview.png
        ├── workflow.png
        ├── demo-store.png
        ├── destination.png
        └── options.png
```

## Security and Compatibility

- Shopify credentials are entered locally in the desktop application.
- Saved profiles are intended for configuration such as store domains; access tokens are not intended to be saved.
- Review the source code and your own security requirements before using production stores.
- The bundled migration engine is a Windows executable. Its source code is not included in this repository.
- Keep `Shopify_Theme_Data_Importer.exe` alongside the dashboard installation. Do not rename or separate it.
- Python is required on the installation/build machine. End users do not need Python after a successful bundled installation.
- The Shopify API version can be overridden using `SHOPIFY_API_VERSION`. The current source default is `2026-04`. Check Shopify's currently supported API versions before changing it.
- Import coverage depends on the bundled engine, source data availability and the access scopes granted to the Shopify app.
- Not every Shopify resource or private field can be transferred.
- Demo storefront extraction is not a complete Shopify theme clone. It does not provide private theme source code, unpublished settings, apps, backend data or rights to redistribute licensed theme files.
- Only migrate stores and content you are authorized to access. Follow Shopify requirements and the relevant theme provider's licensing terms.

## Troubleshooting

| Problem | Solution |
|---|---|
| Git is not recognized | Install Git and reopen Command Prompt. |
| Python is not detected | Install Python 3.10+ and enable Add Python to PATH. |
| `winget` is not recognized | Install or update App Installer from Microsoft Store. |
| Python build dependencies fail | Check your internet connection and retry the installer. |
| PowerShell blocks the installer | Run the PowerShell command from Step 5. |
| Dashboard does not start | Check `dashboard_error.log` next to the installed application. |
| Dashboard cannot launch the importer | Confirm both executable files are installed in the same directory. |
| Desktop window does not open | Install the [Microsoft Edge WebView2 Evergreen Runtime](https://developer.microsoft.com/en-us/microsoft-edge/webview2/). |

## Contributing

Suggestions, bug reports and improvements are welcome.

- [Open an issue](https://github.com/hmshahidshabbir/Shopify-Store-Migration/issues)
- Fork the repository and submit a pull request with a clear description of your changes.

## License

No open-source license is currently specified in this repository. Until a license is added, do not assume the code can be reused or redistributed without permission.

The bundled migration engine is distributed as a binary and its source code is not included in this repository.

---

<div align="center">

### Spend less time setting up stores. More time building them.

**Shopify Store Migration**

A practical migration tool for Shopify developers and agencies.

[Star this repository](https://github.com/hmshahidshabbir/Shopify-Store-Migration) · [Report an issue](https://github.com/hmshahidshabbir/Shopify-Store-Migration/issues)

</div>
