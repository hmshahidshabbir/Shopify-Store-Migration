
<div align="center">

# Shopify Store Migration

### Turn hours of Shopify demo-store setup into a guided workflow that takes minutes.

**Install the app. Connect your stores. Add your credentials. Choose what to import. Run.**

A Windows desktop utility for Shopify developers and agencies who build stores for clients, work with premium theme demos, or move supported data between Shopify stores.

<p>
  <a href="https://www.shopify.com/">
    <img src="https://img.shields.io/badge/Shopify-Store%20Platform-7AB55C?style=for-the-badge&logo=shopify&logoColor=white" alt="Shopify">
  </a>
  <a href="https://themeforest.net/">
    <img src="https://img.shields.io/badge/ThemeForest-Theme%20Marketplace-82B440?style=for-the-badge&logo=envato&logoColor=white" alt="ThemeForest">
  </a>
  <a href="https://elements.envato.com/">
    <img src="https://img.shields.io/badge/Envato-Theme%20%26%20Creative%20Assets-82B440?style=for-the-badge&logo=envato&logoColor=white" alt="Envato">
  </a>
  <br>
  <img src="https://img.shields.io/badge/Windows-10%20%2F%2011-0078D4?style=for-the-badge&logo=windows&logoColor=white" alt="Windows 10 and 11">
  <img src="https://img.shields.io/badge/Desktop%20App-StoreBridge-087F6E?style=for-the-badge" alt="StoreBridge desktop app">
  <img src="https://img.shields.io/badge/Interface-English%20%2F%20Urdu-orange?style=for-the-badge" alt="English and Urdu">
</p>

[Quick Start](#-quick-start) · [Screenshots](#-see-it-in-action) · [Workflows](#-two-workflows-one-tool) · [Features](#-built-to-save-developer-time)

</div>

---

## Why this tool?

Setting up a Shopify store from a premium theme demo can involve a lot of repetitive work.

You install a theme, open its demo, then start rebuilding the experience: adding products, uploading images, recreating collections, copying descriptions, and setting up blog content. If you do this for multiple clients, you repeat much of that work again and again.

**Shopify Store Migration is designed to automate the supported data-transfer part of that process.**

Instead of manually recreating every supported item, use the demo storefront or another Shopify store as your source, connect the destination, choose the data, and let the migration engine do the repetitive work.

<div align="center">

### The simple idea

<table>
<tr>
<td align="center" width="28%">

**THEME DEMO**

ThemeForest · Envato · Other providers

</td>
<td align="center" width="12%">

### ➜

</td>
<td align="center" width="32%">

**STOREBRIDGE**

Connect · Check · Select · Import

</td>
<td align="center" width="12%">

### ➜

</td>
<td align="center" width="16%">

**YOUR STORE**

Shopify

</td>
</tr>
</table>

**From hours of repetitive setup to a guided migration that can often finish in minutes.**

</div>

> Actual migration time depends on the amount of content, source storefront availability, network speed, Shopify API limits, and the resources being imported.

## 🎨 Two workflows. One tool.

### 1. Theme Demo → My Store

**Start with a theme demo. Finish with a store populated with its supported demo content.**

Bought a Shopify theme from [ThemeForest](https://themeforest.net/), [Envato](https://elements.envato.com/), or another theme provider?

When the theme has an accessible demo storefront, this workflow can use that storefront as the source. Connect the Shopify store where you installed the theme, provide the required details, select what you want to import, and start.

<details>
<summary><strong>What does the workflow look like?</strong></summary>

1. Create or open the Shopify store you control.
2. Install the theme and make its demo storefront available through the supported workflow.
3. Enter the demo storefront URL and any required demo password.
4. Connect the destination Shopify store with the required Admin API credentials.
5. Choose the import options already provided by the dashboard.
6. Run the importer and follow its progress and logs.

</details>

**Supported demo content may include:**

- Product information
- Product images
- Collections
- Blog content
- Other supported storefront data and assets

The benefit: your starting store can be populated with the demo's available products, images, and content, leaving you to focus on branding, configuration, and client-specific changes instead of manually entering demo data item by item.

### 2. Shopify Store → Shopify Store

**Move supported data directly between two Shopify stores.**

Connect a source store and a destination store using Shopify Admin API credentials. The importer checks the connections and transfers the resources supported by the migration engine and permitted by the granted API scopes.

Useful when you need to:

- Move a client's supported catalogue to a new store.
- Reuse product and collection data across client stores.
- Set up multiple stores with similar catalogues.
- Reduce manual copy-and-paste work between stores.

## 👀 See it in action

The screenshots below are from the actual StoreBridge desktop dashboard.

<table>
<tr>
<td colspan="2" align="center">
<strong>Migration running — progress, counters, and controls</strong><br>
<img src="docs/screenshots/run-overview.png" alt="StoreBridge importer running with progress, created skipped and failed counters, and stop control" width="100%">
</td>
</tr>
<tr>
<td width="50%" align="center">
<strong>Step 1 — Choose your workflow</strong><br>
<img src="docs/screenshots/workflow.png" alt="Choose Theme demo to My new store or Shopify store to Shopify store" width="100%">
</td>
<td width="50%" align="center">
<strong>Step 2 — Enter the demo storefront</strong><br>
<img src="docs/screenshots/demo-store.png" alt="Demo store URL and password step" width="100%">
</td>
</tr>
<tr>
<td width="50%" align="center">
<strong>Step 3 — Connect your destination</strong><br>
<img src="docs/screenshots/destination.png" alt="Destination store domain and Shopify Admin API credential options" width="100%">
</td>
<td width="50%" align="center">
<strong>Step 4 — Choose what to import</strong><br>
<img src="docs/screenshots/options.png" alt="Import options including everything, images, products and collections, blogs, and verifier" width="100%">
</td>
</tr>
</table>

## ⚡ Built to save developer time

| Without a migration workflow | With Shopify Store Migration |
|---|---|
| Manually recreate supported demo products | Import supported product data from the source |
| Download and re-upload images one by one | Let the importer process supported images |
| Rebuild collections manually | Transfer supported collections |
| Copy blog content manually | Import supported blog content |
| Repeat setup steps across client stores | Reuse saved store configuration |
| Run scripts and keep track manually | Use a guided dashboard with progress and run history |

### What you get in the dashboard

- **Five-step guided workflow** — mode, source, destination, options, and run.
- **Saved profiles** — save reusable configuration such as store domains.
- **Connection checks** — test destination connectivity before importing.
- **Pre-import counts** — review available counts where supported.
- **Import selection** — choose from the existing options in the dashboard.
- **Live run view** — see progress, elapsed time, and created / skipped / failed counters estimated from logs.
- **Logs and manual details** — expand the run details when you need to inspect activity or answer prompts manually.
- **History and reports** — review previous runs and reports where supported.
- **Light / dark theme** — choose your preferred appearance.
- **English / Urdu interface** — switch the dashboard language.

## 🧭 How it works

```mermaid
flowchart TD
    A["Open StoreBridge"] --> B{"Choose workflow"}
    B --> C["Theme Demo → My Store"]
    B --> D["Shopify Store → Shopify Store"]
    C --> E["Enter demo storefront details"]
    D --> F["Connect source store"]
    E --> G["Connect destination store"]
    F --> G
    G --> H["Test connection and review available data"]
    H --> I["Choose import options"]
    I --> J["Run migration"]
    J --> K["Review progress, logs and report"]
```

**Your part:** install the app, enter the store details and credentials, choose the data, and start the run.

**The tool's part:** handle the supported migration steps through the bundled importer.

## 🚀 Quick Start

Install Shopify Store Migration on Windows 10 or Windows 11 (64-bit).

### Platform requirements

- Windows 10 or Windows 11 (64-bit)
- Python 3.10 or newer for installation/build
- Git (required only when cloning the repository)
- Microsoft Edge WebView2 Runtime
- Windows PowerShell

> The complete bundled application is Windows-only. The migration engine included in this repository is a Windows `.exe`; macOS and Linux are not supported by this package.

### Step 1 — Open Command Prompt

1. Press `Windows + R`.
2. Type `cmd`.
3. Press Enter.

### Step 2 — Check and install dependencies

First, check whether Windows Package Manager is available:

```cmd
winget --version
```

If Windows does not recognize `winget`, install or update **App Installer** from the Microsoft Store.

Now run the following commands in CMD:

**Check and install Git if missing:**

```cmd
where git >nul 2>&1 || winget install --id Git.Git -e --source winget
```

**Check and install Python if missing:**

```cmd
where py >nul 2>&1 || winget install --id Python.Python.3.12 -e --source winget
```

**Check and install Microsoft Edge WebView2 Runtime if missing:**

```cmd
winget install --id Microsoft.EdgeWebView2Runtime -e --source winget
```

> If Git or Python is installed, close CMD and open it again so Windows can refresh PATH.

For manual Python installation, download it from [python.org](https://www.python.org/downloads/windows/) and enable **Add Python to PATH** during setup.

### Step 3 — Verify dependencies

Run:

```cmd
git --version
py --version
py -m pip --version
powershell -NoProfile -Command "$PSVersionTable.PSVersion"
```

Make sure Python is version 3.10 or newer.

### Step 4 — Download the project

Run these commands in CMD:

```cmd
cd /d "%USERPROFILE%\Desktop"

git clone https://github.com/hmshahidshabbir/Shopify-Store-Migration.git

cd Shopify-Store-Migration
```

Alternatively, download the ZIP from the [GitHub repository](https://github.com/hmshahidshabbir/Shopify-Store-Migration), extract it, and open CMD inside the extracted project folder.

### Step 5 — Install Shopify Store Migration

Make sure CMD is currently open inside the project folder.

Run:

```cmd
powershell -NoProfile -ExecutionPolicy Bypass -File ".\install.ps1"
```

The installer will:

- Prepare the dashboard build environment.
- Install required Python build dependencies.
- Build the desktop dashboard.
- Prepare the migration engine.
- Install the application under:

```text
%LOCALAPPDATA%\Programs\ShopifyStoreMigration
```

- Create Desktop and Start Menu shortcuts.

Wait until the installer finishes successfully.

### Step 6 — Launch the application

Open **Shopify Store Migration** using either:

- The Desktop shortcut.
- The Start Menu shortcut.

Connect your Shopify stores, enter the required credentials, select the resources you want to import, and start your migration.

### Troubleshooting

| Issue | Solution |
|---|---|
| `git is not recognized` | Install Git, reopen CMD, and retry. |
| `py is not recognized` | Install Python 3.10+ and enable Add Python to PATH. |
| `winget is not recognized` | Install or update App Installer from Microsoft Store. |
| Python build dependencies fail | Check your internet connection and run the installer again. |
| PowerShell blocks the installer | Use the PowerShell command provided in Step 5. |
| Desktop window does not open | Install the [Microsoft Edge WebView2 Evergreen Runtime](https://developer.microsoft.com/en-us/microsoft-edge/webview2/). |

> Python is required on the installation/build machine. End users do not need to install Python separately after a successful bundled installation.

## 🛠️ Manual build

To build only the dashboard executable:

```powershell
.\build_exe.bat
```

This creates `ImporterDashboard.exe` in the repository folder. Keep it alongside `Shopify_Theme_Data_Importer.exe`; the dashboard launches the bundled engine.

## 📁 Repository structure

```text
Shopify-Store-Migration/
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
└── docs/
    └── screenshots/
        ├── run-overview.png
        ├── workflow.png
        ├── demo-store.png
        ├── destination.png
        └── options.png
```

## 🔐 Security, compatibility & important limitations

- Shopify credentials are entered locally in the desktop application.
- Saved profiles are intended for configuration such as store domains; access tokens are not intended to be saved.
- Review the code and your own security requirements before using production stores.
- The bundled migration engine is a Windows executable; its source code is not included in this repository.
- Keep `Shopify_Theme_Data_Importer.exe` alongside the dashboard installation. Do not rename or separate it.
- Python is required on the developer/build machine. End users do not need Python after the dashboard has been built and installed.
- The Shopify API version can be overridden with `SHOPIFY_API_VERSION`. The current source default is `2026-04`; check Shopify's currently supported API versions before changing it.
- Import coverage depends on the bundled engine, source data availability, and the access scopes granted to the Shopify app. Not every Shopify resource or private field can be transferred.
- Demo storefront extraction is **not** a full theme clone. It does not provide private theme source code, unpublished settings, apps, backend data, or rights to redistribute licensed theme files.
- Use only stores and content you are authorized to access and migrate. Follow Shopify's requirements and the relevant theme provider's licensing terms.

## 🧯 Troubleshooting

| Issue | What to check |
|---|---|
| Dashboard does not start | Check `dashboard_error.log` next to the installed application. |
| Dashboard cannot launch the importer | Confirm both `.exe` files are installed in the same directory. |
| PowerShell blocks the installer | Run the PowerShell command provided in Step 5. |
| Python is not detected | Reinstall Python and enable **Add Python to PATH**. |
| Desktop window does not open | Install the [Microsoft Edge WebView2 Evergreen Runtime](https://developer.microsoft.com/en-us/microsoft-edge/webview2/). |

## 🤝 Contributing

Ideas, bug reports, and improvements are welcome.

- [Open an issue](https://github.com/hmshahidshabbir/Shopify-Store-Migration/issues)
- Fork the repository and submit a pull request with a clear description of your changes.

## 📄 License

No open-source license is currently specified in this repository. Until a license is added, do not assume the code can be reused or redistributed without permission. The bundled migration engine is distributed as a binary and its source is not included here.

---

<div align="center">

### Stop rebuilding demo content. Start building the store.

**Shopify Store Migration** — a practical desktop utility for Shopify developers.

[⭐ Star this repository](https://github.com/hmshahidshabbir/Shopify-Store-Migration) · [🐛 Report an issue](https://github.com/hmshahidshabbir/Shopify-Store-Migration/issues)

</div>
