"""Write tpl-SUIT_T1w.nii.gz from the lab's file (DiedrichsenLab/cerebellar_atlases).

The lab's template, tpl-SUIT/tpl-SUIT_T1w.nii at commit 6857dfa of
https://github.com/DiedrichsenLab/cerebellar_atlases, stores int16 values with scl_slope
0.010063549503684044 and scl_inter 0: values from 0 to 329.75, about 30,900 of them. The copy
TemplateFlow took in April 2024 held the integer part of those values (330 distinct values;
the voxels below 1 became 0).

This script copies the lab's stored int16 values and their scaling, which already follow
TemplateFlow's rule (scl_slope = max / 32767, scl_inter 0), reoriented to RAS if needed. The
sform and qform carry code 5 (template): SUIT space is the space of this template, not MNI-152.

Usage: python copy_t1w.py LAB_T1W OUT_FILE
e.g.   python copy_t1w.py tpl-SUIT_T1w.nii tpl-SUIT_T1w.nii.gz
"""

import sys

import nibabel as nb
import numpy as np
from nibabel.orientations import apply_orientation, axcodes2ornt, inv_ornt_aff, io_orientation, ornt_transform

src, out = sys.argv[1:3]
im = nb.load(src)
if im.get_data_dtype() != np.int16:
    raise SystemExit(f'{src}: expected int16 data, found {im.get_data_dtype()}')
slope, inter = im.dataobj.slope, im.dataobj.inter
if inter != 0:
    raise SystemExit(f'{src}: scl_inter is {inter}, not 0')
ornt = ornt_transform(io_orientation(im.affine), axcodes2ornt('RAS'))
data = apply_orientation(np.asanyarray(im.dataobj.get_unscaled()), ornt)
affine = im.affine @ inv_ornt_aff(ornt, im.shape)
hdr = im.header.copy()
nii = nb.Nifti1Image(data.astype(np.int16), affine, hdr)
nii.header.set_slope_inter(slope, 0.0)
nii.header.set_sform(affine, 5)
nii.header.set_qform(affine, 5)
nii.header.set_xyzt_units(xyz='mm')
nii.to_filename(out)
