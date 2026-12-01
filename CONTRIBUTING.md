# Contributing to Halflight

Thanks for helping make Halflight better. Most contributions fall into one of three kinds.

## 1. Report a token that looks wrong

[Open a "Token colour" issue](https://github.com/nujtech-oss/halflight-theme/issues/new/choose) and include:
- the language and the theme (Slate or Mist)
- a screenshot
- the scope name. Run **Developer: Inspect Editor Tokens and Scopes** from the Command Palette and click the token.

## 2. Change or add colours

Never edit `themes/*.json` by hand. Those files are built by a script.

1. Edit the palettes, workbench mapping or token rules in `tools/build_themes.py`.
2. Rebuild the themes: `python3 tools/build_themes.py themes`
3. Check the comfort rules: `python3 tools/verify.py`
4. Press **F5** in VS Code to open an Extension Development Host with your changes loaded.
5. Open a pull request with before and after screenshots.

### The comfort rules (enforced in CI)

| Rule | Threshold |
| --- | --- |
| Main text contrast | 7:1 to 12:1 |
| Every syntax colour and comments | 4.5:1 or more |
| Pure black `#000000` or white `#ffffff` backgrounds or text | never |
| Separation between syntax colours, including simulated deuteranopia, protanopia and tritanopia | ΔE 10 or more |

`tools/opt.py` can search for a palette that meets these rules if you're exploring a new variant.

## 3. Propose a new variant

Open a discussion first, with the background and a mockup. Variants share the Halflight design language: a midtone ground, muted colour and the same comfort rules.

## Code of conduct

Everyone taking part agrees to follow our [Code of Conduct](CODE_OF_CONDUCT.md).
