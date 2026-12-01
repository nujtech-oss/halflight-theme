# Halflight: local setup for developers

Use this guide to install and test **Nujtech Halflight** on your own machine before it's on the Marketplace. You don't need to build anything. The ready-made `halflight-theme-1.0.0.vsix` file is in this folder.

What you need:
- VS Code 1.70 or newer. Cursor, VSCodium and Windsurf work the same way.
- Optional, only if you want to change colours or rebuild the package: Python 3.9+ and Node.js 18+.

---

## macOS

### Option A: install from the VS Code window (easiest)

1. Open VS Code.
2. Open the Extensions view with **⌘⇧X**.
3. Click the **⋯** menu at the top of the Extensions view and choose **Install from VSIX…**.
4. Select `halflight-theme-1.0.0.vsix` from this folder.
5. Press **⌘K** then **⌘T**, or run **Preferences: Color Theme** from **⌘⇧P**, and pick **Halflight Slate** or **Halflight Mist**.

### Option B: install from Terminal

1. One-time setup: in VS Code, press **⌘⇧P** and run **Shell Command: Install 'code' command in PATH**.
2. Then run:

```bash
cd path/to/halflight
code --install-extension halflight-theme-1.0.0.vsix
```

For Cursor, use `cursor --install-extension halflight-theme-1.0.0.vsix`.

### Install the recommended font (optional)

```bash
brew install --cask font-jetbrains-mono
```

Or download it from https://www.jetbrains.com/lp/mono/, open the `.ttf` files and click **Install** in Font Book. Restart VS Code afterwards.

---

## Windows

### Option A: install from the VS Code window (easiest)

1. Open VS Code.
2. Open the Extensions view with **Ctrl+Shift+X**.
3. Click the **⋯** menu at the top of the Extensions view and choose **Install from VSIX…**.
4. Select `halflight-theme-1.0.0.vsix`.
5. Press **Ctrl+K** then **Ctrl+T**, and pick **Halflight Slate** or **Halflight Mist**.

### Option B: install from PowerShell

The VS Code installer adds `code` to your PATH by default. If you unticked that option, reinstall VS Code or use Option A.

```powershell
cd "$HOME\Documents\Nujtech-Tools\DeveloperTools\halflight"   # wherever you copied the folder
code --install-extension .\halflight-theme-1.0.0.vsix
```

### Install the recommended font (optional)

```powershell
winget install -e --id JetBrains.JetBrainsMono
```

Or download it from https://www.jetbrains.com/lp/mono/, right-click the `.ttf` files and choose **Install for all users**. Restart VS Code afterwards.

---

## Recommended settings (both platforms)

Open **Preferences: Open User Settings (JSON)** and add:

```jsonc
"workbench.colorTheme": "Halflight Slate",
"editor.fontFamily": "'JetBrains Mono', 'IBM Plex Mono', Menlo, Consolas, monospace",
"editor.fontSize": 14,
"editor.lineHeight": 1.6,
"editor.fontLigatures": true,
"terminal.integrated.fontFamily": "'JetBrains Mono', monospace",

// Optional: Slate when your OS is dark, Mist when it's light
"window.autoDetectColorScheme": true,
"workbench.preferredDarkColorTheme": "Halflight Slate",
"workbench.preferredLightColorTheme": "Halflight Mist"
```

---

## What to check before publishing

Open a couple of real projects and look at:

- [ ] TypeScript or JavaScript, Python, JSON, Markdown and HTML/CSS files
- [ ] The integrated terminal: run `git status` and `npm test` (or similar) to see the colours
- [ ] A git diff (Source Control view, click a changed file) and a merge conflict if you have one
- [ ] Search results, find highlights (**⌘F** / **Ctrl+F**), the suggestion popup and hover cards
- [ ] Errors and warnings: add a typo so a red squiggle shows
- [ ] Both themes in a bright room and in the evening

---

## Making changes and rebuilding (optional)

The colours are built from one Python file, so never edit the theme JSON by hand.

macOS / Linux:

```bash
cd path/to/halflight
python3 tools/build_themes.py themes     # regenerate both themes
python3 tools/verify.py                  # check contrast and colour-blind rules
npx @vscode/vsce package
code --install-extension halflight-theme-1.0.0.vsix --force
```

Windows (PowerShell):

```powershell
cd "$HOME\Documents\Nujtech-Tools\DeveloperTools\halflight"
py tools\build_themes.py themes
py tools\verify.py
npx @vscode/vsce package
code --install-extension .\halflight-theme-1.0.0.vsix --force
```

Then run **Developer: Reload Window** from the Command Palette to see the change.

**Faster loop while tuning colours:** open the `halflight` folder in VS Code and press **F5**. A second "Extension Development Host" window opens with the theme loaded. Edit a colour, rebuild the theme JSON, then reload that window with **⌘R** / **Ctrl+R**.

`tools/verify.py` checks the comfort rules (contrast, no pure black or white, colour-blind separation) and is the same check CI runs.

---

## Uninstall

- From the window: Extensions view → **Nujtech Halflight** → **Uninstall**.
- From Terminal or PowerShell: `code --uninstall-extension nujtech.halflight-theme`

---

## Folder map

```
DeveloperTools/halflight/          ← this is the whole GitHub repo
├─ halflight-theme-1.0.0.vsix      ← install this
├─ package.json
├─ themes/                         ← built theme JSON (Slate + Mist)
├─ images/                         ← icon, logo, screenshots, social preview, Nujtech logos
├─ tools/
│  ├─ build_themes.py              ← edit palettes here
│  ├─ verify.py                    ← comfort-rule check (runs in CI)
│  ├─ chk.py, opt.py               ← contrast helpers and palette optimiser
├─ docs/previews.html              ← the original design samples
├─ .github/                        ← CI, release workflow, issue and PR templates
├─ README.md                       ← GitHub and Marketplace page
├─ LOCAL-SETUP.md                  ← this file
├─ PUBLISHING.md                   ← one-time setup and release steps
├─ LAUNCH.md                       ← launch plan to get users and stars
├─ CONTRIBUTING.md, CODE_OF_CONDUCT.md, CHANGELOG.md, LICENSE
```
