<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="images/halflight-logo-dark.png">
    <img src="images/halflight-logo.png" alt="Halflight, a theme by Nujtech" width="420">
  </picture>
</p>

<p align="center"><b>Calm midtone themes for VS Code that sit between dark and light.</b><br>Easy on the eyes for long sessions, readable for everyone.</p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=nujtech.halflight-theme"><img src="https://img.shields.io/visual-studio-marketplace/v/nujtech.halflight-theme?label=VS%20Marketplace&color=43474f" alt="VS Marketplace version"></a>
  <a href="https://marketplace.visualstudio.com/items?itemName=nujtech.halflight-theme"><img src="https://img.shields.io/visual-studio-marketplace/i/nujtech.halflight-theme?color=43474f" alt="Installs"></a>
  <a href="https://open-vsx.org/extension/nujtech/halflight-theme"><img src="https://img.shields.io/open-vsx/v/nujtech/halflight-theme?label=Open%20VSX&color=43474f" alt="Open VSX version"></a>
  <a href="https://github.com/nujtech-oss/halflight-theme/stargazers"><img src="https://img.shields.io/github/stars/nujtech-oss/halflight-theme?style=flat&color=efbb9f" alt="GitHub stars"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-c5c8cc" alt="MIT license"></a>
</p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=nujtech.halflight-theme"><b>Install for VS Code</b></a> ·
  <a href="https://open-vsx.org/extension/nujtech/halflight-theme"><b>Install for Cursor / VSCodium</b></a> ·
  <a href="#palette">Palette</a> ·
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

<p align="center"><img src="images/slate-mist.gif" alt="Halflight Slate switching to Halflight Mist" width="640"></p>

---

## Two themes, one calm design

| Halflight Slate | Halflight Mist |
| :---: | :---: |
| ![Halflight Slate](images/slate.png) | ![Halflight Mist](images/mist.png) |
| A cool blue-grey midtone with soft apricot and pale-sky highlights. | A soft mist-grey light theme with deep plum, indigo and moss inks. |

Most themes are either near-black or near-white. Halflight lives in the middle. It's soft enough that there's no glare at night, and bright enough to use in a sunny room.

## Why your eyes will thank you

| | |
| --- | --- |
| **Gentle contrast** | Main text is 7.5:1 in Slate and 9.6:1 in Mist. That passes WCAG AAA without the 15:1+ glare of white on near-black. |
| **Every token readable** | Every syntax colour is at least 4.8:1 and comments are at least 4.5:1, so all code meets WCAG AA. Nothing is faded out. |
| **No pure black or white** | Backgrounds sit mid-range, so your eyes adjust less when you glance between the editor, docs and the room. |
| **Muted, calm colour** | Colours are kept to roughly half the saturation of typical vivid themes. Nothing competes for your focus. |
| **Colour-blind safe** | Tested in simulations of deuteranopia, protanopia and tritanopia. Every syntax pair stays clearly distinct (ΔE ≥ 10). |
| **Checked on every change** | `tools/verify.py` runs in CI and fails the build if any of the rules above break. |

It themes the whole workbench, including newer parts like sticky scroll, Copilot chat and inline chat, inline suggestions, the Test Explorer and coverage, notebooks, the Source Control graph and multi-file diffs. Syntax covers semantic highlighting, terminal ANSI colours, git decorations, diff and merge views, bracket pairs and guides, doc comments, template strings, Markdown, HTML/JSX, CSS, JSON, YAML and Rust.

## Install

**VS Code:** open Extensions (`Ctrl+Shift+X` / `⌘⇧X`), search **Nujtech Halflight** and click **Install**. Then run **Preferences: Color Theme** and pick **Halflight Slate** or **Halflight Mist**.

**Cursor, VSCodium, Windsurf:** search the same name. These editors install from [Open VSX](https://open-vsx.org/extension/nujtech/halflight-theme).

**From the command line:**

```bash
code --install-extension nujtech.halflight-theme
```

### Follow your OS light/dark mode

```jsonc
"window.autoDetectColorScheme": true,
"workbench.preferredDarkColorTheme": "Halflight Slate",
"workbench.preferredLightColorTheme": "Halflight Mist"
```

## Recommended fonts

Themes can't ship fonts, but these free fonts suit Halflight's calm look:

| Font | Why | Get it |
| --- | --- | --- |
| **JetBrains Mono** | Tall letters and clear shapes for long reading. | [jetbrains.com/lp/mono](https://www.jetbrains.com/lp/mono/) |
| **IBM Plex Mono** | A warm, humanist feel. Its italics look great on comments. | [Google Fonts](https://fonts.google.com/specimen/IBM+Plex+Mono) |
| **Fira Code** | Popular programming ligatures. | [Google Fonts](https://fonts.google.com/specimen/Fira+Code) |
| **Source Code Pro** | Light and airy. Clean at small sizes. | [Google Fonts](https://fonts.google.com/specimen/Source+Code+Pro) |

```jsonc
"editor.fontFamily": "'JetBrains Mono', 'IBM Plex Mono', monospace",
"editor.fontSize": 14,
"editor.lineHeight": 1.6,
"editor.fontLigatures": true
```

## Palette

| Role | Slate | Mist |
| --- | --- | --- |
| Editor background | `#43474f` | `#c5c8cc` |
| Text | `#e4e7ec` | `#1d2128` |
| Comments | `#afb7c2` | `#474e57` |
| Keywords | `#efbb9f` | `#541750` |
| Functions | `#b9e4fd` | `#21246c` |
| Strings | `#d5facc` | `#284107` |
| Numbers and constants | `#c6c97f` | `#6a473d` |
| Types and classes | `#dfa9da` | `#4e3b76` |
| Properties | `#8acbb7` | `#015455` |

## Contributing

Found a token that looks off in your language? [Open an issue](https://github.com/nujtech-oss/halflight-theme/issues/new/choose) with a screenshot. Pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for how the colours are built and checked.

**If Halflight makes your day a little easier on the eyes, please ⭐ star the repo.** It helps other developers find it.

---

<p align="center">
  <a href="https://github.com/nujtech-oss">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="images/nujtech-logo-white-400w.png">
      <img src="images/nujtech-logo-color-400w.png" alt="Nujtech" height="28">
    </picture>
  </a><br>
  <sub>Made and maintained by Nujtech. Free and open source under the MIT license.</sub>
</p>
