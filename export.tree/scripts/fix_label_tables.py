"""Correct the label tables of the GIFTI atlases of tpl-SUIT.

The lab's label files (DiedrichsenLab/cerebellar_atlases, copied by TemplateFlow byte for
byte) have two kinds of slips in their label tables:

- tpl-SUIT_atlas-Buckner2011_seg-17n_dseg.label.gii has no entry for key 17 (Network_17),
  and tpl-SUIT_atlas-Diedrichsen2009_dseg.label.gii none for key 28 (Right_X), although
  vertices carry those values. This script adds them, with the colours of the lab's LUT
  files (atl-Buckner17.lut, atl-Anatom.lut), as the other entries have.
- tpl-SUIT_atlas-Buckner2011_seg-7n_dseg.label.gii names key 6 "Netowrk6"; it becomes
  "Network6".

Only the text of the label table changes; the data arrays are copied as they are.

Usage: python fix_label_tables.py IN_FILE OUT_FILE
"""

import re
import sys
from pathlib import Path

ADD = {
    'tpl-SUIT_atlas-Buckner2011_seg-17n_dseg.label.gii': (
        16,
        '<Label Alpha="1.0" Blue="0.51" Green="0.494" Key="17" Red="1.0">Network_17</Label>',
    ),
    'tpl-SUIT_atlas-Diedrichsen2009_dseg.label.gii': (
        27,
        '<Label Alpha="1.0" Blue="0.6" Green="0.0" Key="28" Red="1.0">Right_X</Label>',
    ),
}
RENAME = {
    'tpl-SUIT_atlas-Buckner2011_seg-7n_dseg.label.gii': ('>Netowrk6</Label>', '>Network6</Label>'),
}

src, out = sys.argv[1:3]
name = Path(out).name
text = Path(src).read_text(encoding='utf-8')
if name in ADD:
    after, entry = ADD[name]
    last = re.search(rf'<Label [^>]*Key="{after}"[^>]*>[^<]*</Label>', text)
    if last is None or f'Key="{after + 1}"' in text:
        raise SystemExit(f'{src}: key {after} not found, or key {after + 1} already there')
    text = text[: last.end()] + entry + text[last.end() :]
if name in RENAME:
    old, new = RENAME[name]
    if text.count(old) != 1:
        raise SystemExit(f'{src}: {old} not found once')
    text = text.replace(old, new)
if name not in ADD and name not in RENAME:
    raise SystemExit(f'{name}: nothing to change')
Path(out).write_text(text, encoding='utf-8')
