"""Write the README that the VS Code Marketplace and Open VSX show.

GitHub renders <picture> and switches logos for dark mode. The Marketplace
does not: it prints <picture> and <source> as text. This keeps README.md as
the one source and, for the stores, reduces each <picture> to its <img>.
`vsce package --readme-path .store/README.md` packages the result.

vsce rewrites relative Markdown links and <img src>, but not <a href>, so a
relative href would be a dead link on the store page: the build fails on one.
"""
import pathlib
import re
import sys

source = pathlib.Path("README.md").read_text(encoding="utf-8")
store = re.sub(r"<picture>[\s\S]*?(<img\b[^>]*>)[\s\S]*?</picture>", r"\1", source)

if re.search(r"</?(picture|source)\b", store, re.I):
    sys.exit("store_readme: a <picture> or <source> tag is left without an <img> inside it")
relative = re.findall(r'\b(?:href|srcset)="(?!https?://|#|mailto:)([^"]+)"', store)
if relative:
    sys.exit("store_readme: HTML links must be absolute for the store page: " + ", ".join(relative))

out = pathlib.Path(".store/README.md")
out.parent.mkdir(exist_ok=True)
out.write_text(store, encoding="utf-8")
print("store_readme: wrote", out)
