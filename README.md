<div align="center">

# Shopify Store Migration

### From a blank Shopify store to a demo-populated storefront — without hours of manual setup.

**Install the Shopify app. Connect your stores. Add your credentials. Start migrating.**

A Windows desktop utility built for Shopify developers who regularly set up stores, reproduce demo storefronts, or move supported data between client stores.

<p>
  <img src="https://img.shields.io/badge/Platform-Windows%2010%2F11-0078D4?style=for-the-badge&logo=windows&logoColor=white" alt="Windows 10 and 11">
  <img src="https://img.shields.io/badge/Interface-Desktop-20232A?style=for-the-badge" alt="Desktop application">
  <img src="https://img.shields.io/badge/Workflows-2-16A34A?style=for-the-badge" alt="Two workflows">
  <img src="https://img.shields.io/badge/Languages-English%20%2F%20Urdu-orange?style=for-the-badge" alt="English and Urdu">
</p>

[Get started](#-get-started) · [See how it works](#-how-it-works) · [Screenshots](#-screenshots) · [Features](#-what-it-does)

</div>

---

## The problem: store setup takes time

If you build Shopify stores for clients, you know the routine:

- Install a theme and open its demo storefront.
- Recreate the demo's products and collections.
- Download, upload, and organize product images.
- Re-enter descriptions, blog content, and other supported data.
- Repeat the same setup work for another client store.

That can turn a simple theme setup into **hours of repetitive work**.

## The idea: let the migration engine do the repetitive part

Shopify Store Migration brings the supported migration process into one desktop dashboard.

For a compatible theme demo workflow, you can use the theme provider's publicly accessible demo storefront as the source, connect your own Shopify store, choose what to import, and let the tool handle the supported data.

The goal is simple: **turn hours of manual demo-content setup into a workflow that can often be completed in minutes.** Actual time depends on the amount of data, storefront availability, network speed, and Shopify API limits.

<div align="center">

```text
THEME DEMO / SOURCE STORE
          │
          ▼
   Shopify Store Migration
   • Connect
   • Check
   • Select
   • Import
          │
          ▼
     YOUR SHOPIFY STORE
```

</div>

## 🎨 Workflow 1 — Theme Demo → My Store

### Bring a theme demo's supported storefront content into your Shopify store

Bought or selected a theme from a provider such as **ThemeForest / Envato** or another theme marketplace?

If the theme has an accessible demo storefront and its content is supported by the migration engine, you can use that demo as the source instead of manually rebuilding everything from scratch.

**Typical workflow**

1. Create or open the Shopify store you are setting up.
2. Install the Shopify app / theme as required by the existing workflow.
3. Open the theme provider's demo storefront.
4. Launch the desktop utility and enter the required source and destination details.
5. Choose the available import options and start the process.
6. Review the logs and migration report.

**What can come across?**

Depending on what the demo storefront exposes and what the migration engine supports, this can include:

- Products and product information
- Product images
- Collections
- Blog content
- Other supported storefront data and assets

The aim is to get your store populated with the demo's available products, images, and content, so you can move on to client-specific customization rather than manually entering demo data item by item.

> **Important:** This workflow imports supported data exposed by the demo storefront. It does not automatically copy a theme's private source code, licensed theme files, unpublished settings, apps, backend data, or every part of the original demo. You must have the appropriate rights to use the theme and its content.

## 🔁 Workflow 2 — Shopify Store → Shopify Store

### Move supported data from one Shopify store to another

When you already have a source Shopify store, use the direct Admin API workflow.

Connect the source and destination stores using the required Shopify app credentials and access scopes. The tool checks the connections and migrates the supported resources available to those credentials.

Useful for:

- Moving a client's existing catalogue to a new store
- Reusing supported product and collection data across stores
- Setting up multiple client stores with similar catalogues
- Reducing repetitive copy-and-paste work between stores

The exact resources available depend on the migration engine and the permissions granted by each store.

## ⚡ How it works

<div align="center">

| Step | What you do |
|:---:|---|
| **1** | Choose **Theme Demo → My Store** or **Store → Store** |
| **2** | Add the source and destination store details |
| **3** | Enter the required credentials locally |
| **4** | Run connection checks and review available data |
| **5** | Select import options and start the migration |
| **6** | Follow progress, logs, history, and reports where supported |

</div>

**No need to manually recreate every supported product, image, collection, or blog entry one by one.** Configure the workflow, review what is available, and let the migration engine handle the repetitive transfer.

## 📸 Screenshots

<p align="center"><i>Application screenshots will be added here. The filenames below are ready for the repository's screenshot folder.</i></p>

<table>
  <tr>
    <td width="50%" align="center">
      <b>01 · Main dashboard</b><br>
      <sub>Start a migration and access saved store profiles.</sub><br><br>
      <img src="docs/screenshots/dashboard.png" alt="Main dashboard" width="100%">
    </td>
    <td width="50%" align="center">
      <b>02 · Choose migration workflow</b><br>
      <sub>Select the demo storefront or direct store-to-store workflow.</sub><br><br>
      <img src="docs/screenshots/migration-modes.png" alt="Migration workflow selection" width="100%">
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <b>03 · Connect your stores</b><br>
      <sub>Configure source and destination details and check connections.</sub><br><br>
      <img src="docs/screenshots/store-connection.png" alt="Store connection screen" width="100%">
    </td>
    <td width="50%" align="center">
      <b>04 · Migration activity</b><br>
      <sub>Monitor progress and inspect logs or reports where supported.</sub><br><br>
      <img src="docs/screenshots/import-progress.png" alt="Migration progress and logs" width="100%">
    </td>
  </tr>
</table>

Add real application captures to `docs/screenshots/` with the filenames shown above. Hide access tokens, private store information, and customer data before publishing.

## 🧰 What it does

- **Two migration workflows** — demo storefront to your store, or Shopify store to Shopify store.
- **Guided dashboard** — a five-step workflow to keep setup and migration organized.
- **Import options** — use the import choices already provided by the migration engine and dashboard.
- **Connection checks** — verify store connections before starting.
- **Pre-import counts** — review available item counts where supported.
- **Progress and logs** — follow the run and inspect available migration activity.
- **Run history and reports** — review previous runs and results where supported.
- **Saved profiles** — reuse store configuration such as domains.
- **Light and dark themes** — choose the dashboard appearance.
- **English and Urdu UI** — use the interface language that suits you.

Access tokens are not intended to be saved in profiles. Credentials are entered locally; review the code and your own security requirements before using production stores.

## 🚀 Get started

### Platform requirements

- Windows 10 or Windows 11 (64-bit)
- Python 3.10 or newer for installation/build
- Git (optional, if cloning the repository)
- Microsoft Edge WebView2 Runtime (may already be installed)

**The complete bundled application is Windows-only.** The migration engine included in this repository is a Windows `.exe`; macOS and Linux are not supported by this package.

### 1. Install Python

Download Python from [python.org](https://www.python.org/downloads/windows/).

During setup, enable **Add Python to PATH**.

### 2. Download the project

**Using Git**

```powershell
git clone https://github.com/hmshahidshabbir/Shopify-Store-Migration.git
cd Shopify-Store-Migration
```

Or download the ZIP from the [GitHub repository](https://github.com/hmshahidshabbir/Shopify-Store-Migration) and extract it.

### 3. Run the installer

Open PowerShell in the project folder and run:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\install.ps1
```

The installer builds the dashboard, installs the dashboard and migration engine under:

```text
%LOCALAPPDATA%\Programs\ShopifyStoreMigration
```

It also creates Desktop and Start Menu shortcuts.

### 4. Open the app

Launch **Shopify Store Migration** from the Desktop shortcut or Start Menu.

## 🛠️ Manual build

To build only the dashboard executable:

```powershell
.\build_exe.bat
```

This creates `ImporterDashboard.exe` in the repository folder. Keep it alongside `Shopify_Theme_Data_Importer.exe`; the dashboard launches the bundled engine.

## 📂 Project structure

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
        ├── dashboard.png
        ├── migration-modes.png
        ├── store-connection.png
        └── import-progress.png
```

## 🔐 Security, compatibility & limitations

- Shopify credentials are entered locally in the desktop application.
- Saved profiles are for configuration such as store domains; access tokens are not intended to be saved.
- Review the code and your own security requirements before using production stores.
- The bundled migration engine is a Windows executable; its source code is not included in this repository.
- Do not rename or separate `Shopify_Theme_Data_Importer.exe` from the dashboard installation.
- Python is required on the developer/build machine. End users do not need Python after the dashboard has been built and installed.
- The Shopify API version can be overridden with `SHOPIFY_API_VERSION`. The current source default is `2026-04`; check Shopify's currently supported API versions before changing it.
- Import coverage depends on the bundled engine, the data exposed by the source, and the access scopes granted to the Shopify app. Not every Shopify resource or private field can be transferred.
- Theme demo extraction is not a full theme clone and does not grant access to private theme source code or licensed assets.
- Use only stores and content you are authorized to access and migrate. Review Shopify's terms, API requirements, and theme-provider licensing terms.

## 🧯 Troubleshooting

| Problem | What to check |
|---|---|
| Dashboard does not start | Check `dashboard_error.log` next to the installed application. |
| Dashboard cannot launch the engine | Confirm both `.exe` files are installed in the same directory. |
| PowerShell blocks the installer | Run `Set-ExecutionPolicy -Scope Process Bypass` in the same PowerShell window, then retry. |
| Python is not detected | Reinstall Python and enable **Add Python to PATH**. |
| Desktop window does not open | Install the [WebView2 Evergreen Runtime](https://developer.microsoft.com/microsoft-edge/webview2/). |

## 🤝 Contributing

Bug reports, ideas, and improvements are welcome.

- [Open an issue](https://github.com/hmshahidshabbir/Shopify-Store-Migration/issues)
- Fork the repository and submit a pull request with a clear description of your changes.

## 📄 License

No open-source license is currently specified in this repository. Until a license is added, do not assume the code can be reused or redistributed without permission. The bundled migration engine is distributed as a binary and its source is not included here.

---

<div align="center">

### Spend less time rebuilding demo content. Spend more time building stores.

**Shopify Store Migration** · A desktop utility for Shopify developers.

[⭐ Star the repository](https://github.com/hmshahidshabbir/Shopify-Store-Migration) · [Report a bug](https://github.com/hmshahidshabbir/Shopify-Store-Migration/issues)

</div>
