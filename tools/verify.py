"""Checks the built themes meet Halflight's comfort rules. Exit code 1 on failure.

Usage: python3 tools/verify.py
"""
import json, sys, os, itertools
sys.path.insert(0, os.path.dirname(__file__))
from chk import cr, lab, sim, de

ROOT = os.path.join(os.path.dirname(__file__), '..', 'themes')
ROLES = {'Keywords': 'kw', 'Functions': 'fn', 'Strings': 'str', 'Numbers and constants': 'num',
         'Types and classes': 'ty', 'Properties and keys': 'prop', 'Comments': 'cm'}
fail = False
for f in sorted(os.listdir(ROOT)):
    t = json.load(open(os.path.join(ROOT, f)))
    bg, ink = t['colors']['editor.background'], t['colors']['editor.foreground']
    tok = {ROLES[r['name']]: r['settings']['foreground'] for r in t['tokenColors'] if r['name'] in ROLES}
    print(f"\n{t['name']}  (editor {bg})")
    checks = [('Text contrast 7-12:1', 7 <= cr(ink, bg) <= 12, f"{cr(ink, bg):.2f}"),
              ('Comments >= 4.5:1', cr(tok['cm'], bg) >= 4.5, f"{cr(tok['cm'], bg):.2f}")]
    for k in ('kw', 'fn', 'str', 'num', 'ty', 'prop'):
        checks.append((f'{k} >= 4.5:1', cr(tok[k], bg) >= 4.5, f"{cr(tok[k], bg):.2f}"))
    ui = ['editorGhostText.foreground', 'problemsErrorIcon.foreground', 'problemsWarningIcon.foreground', 'problemsInfoIcon.foreground',
          'testing.iconPassed', 'testing.iconFailed', 'testing.iconSkipped', 'debugIcon.breakpointForeground', 'editorLightBulb.foreground']
    worst = min(ui, key=lambda k: cr(t['colors'][k], bg))
    checks.append(('UI icons and ghost text >= 3:1', cr(t['colors'][worst], bg) >= 3, f"{cr(t['colors'][worst], bg):.2f} ({worst})"))
    for pill in ('error', 'warning'):
        fg_, bg_ = t['colors'][f'statusBarItem.{pill}Foreground'], t['colors'][f'statusBarItem.{pill}Background']
        checks.append((f'Status bar {pill} text >= 4.5:1', cr(fg_, bg_) >= 4.5, f"{cr(fg_, bg_):.2f}"))
    for h in (bg, ink):
        checks.append((f'{h} is not pure black/white', h.lower() not in ('#000000', '#ffffff'), ''))
    syn = [ink] + [tok[k] for k in ('kw', 'fn', 'str', 'num', 'ty', 'prop')]
    for m in (None, 'deut', 'prot', 'trit'):
        d = min(de(lab(sim(a, m)), lab(sim(b, m))) for a, b in itertools.combinations(syn, 2))
        checks.append((f"Colour separation ({m or 'normal'}) >= 10 dE", d >= 10, f"{d:.1f}"))
    for name, ok, val in checks:
        print(f"  {'PASS' if ok else 'FAIL'}  {name}  {val}")
        fail |= not ok
sys.exit(1 if fail else 0)
