# Changelog

## 1.1.4 (2026-12-30)

- The README links to a short video about Halflight.

## 1.1.3 (2026-12-29)

(1.1.2 was tagged on the wrong commit and never reached the stores.)

- The extension is now called Halflight in the stores, without "Nujtech" in front. The extension ID and theme names are the same, so nothing changes for people who have it.
- The release stops if the tag and the version in `package.json` differ.

## 1.1.1 (2026-12-18)

- Marketplace and Open VSX pages: the Nujtech logo shows as an image, not as `<picture>` markup; the two retired VS Marketplace badges are gone; the License and Contribute links work. The packaged README is made by `tools/store_readme.py`; GitHub keeps the dark-mode logos.

## 1.1.0 (2026-12-05)

- New hand-inked icon: a moon caught between night and day, with stippled light, cross-hatched shadow and a paper-print texture. The README logos and social preview use it too.
- Colours for newer VS Code UI that used to fall back to defaults: sticky scroll, Copilot chat and inline chat, inline suggestions (ghost text), bracket pair guides, outline and suggestion symbol icons, Test Explorer and coverage, debug variables and toolbar, notebooks, the Source Control graph, multi-file diffs and collapsed diff regions, terminal find and command decorations, lightbulbs and status bar error/warning items.
- More syntax: `${}` in template strings, JSDoc/Doxygen tags in doc comments, Rust lifetimes and labels, character literals, CSS `!important`, diff headers and Markdown strikethrough.
- `tools/verify.py` now also checks UI icons, ghost text and status bar items for contrast.
- README: animated Slate and Mist preview.
- Release and CI workflows moved to current GitHub Actions on Node 22.

## 1.0.1 (2026-12-04)

- Releases now publish to the VS Code Marketplace with Trusted Publishing. No changes to the themes.

## 1.0.0 (2026-12-01)

- First release with two themes: Halflight Slate (midtone dim) and Halflight Mist (midtone light).
- Covers the full workbench, syntax, semantic tokens, terminal ANSI colours, git decorations, diff and merge views.
