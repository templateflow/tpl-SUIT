# Spatially Unbiased Infratentorial Template (SUIT)

A T1-weighted template of the human cerebellum and brainstem, the average of the MRI scans of 20
young adults, built by Diedrichsen (2006). It preserves the anatomical detail of the cerebellum much
better than the MNI whole-brain template, and it is spatially unbiased with respect to the affine
alignment to MNI space: on average, each structure lies where it would after affine alignment to the
ICBM152 template. The Diedrichsen lab, now at Western University, distributes it with a flat map of
the cerebellum (Diedrichsen & Zotow, 2015) and cerebellar atlases in its GitHub repository
(https://github.com/DiedrichsenLab/cerebellar_atlases), and in its SUIT toolbox
(https://github.com/jdiedrichsen/suit). That repository also holds cerebellar-only versions of
MNI152NLin6Asym and MNI152NLin2009cSym; TemplateFlow's MNI152NLin6Asym also holds the two
parcellations of Buckner2011 and the maximum-probability map of Diedrichsen2009.

## The lab's README

The lab describes the template in `tpl-SUIT/README.md` of its repository, which was also the
README of this template in TemplateFlow until version 2.0:

> The SUIT template is a cerebellar-only template developed by the Diedrichsen lab (Western University). 
> The template is based on the scans from 20 healthy, young individuals. 
>
> Additional, we have developed a flatmap representation for data visualization. Note that this is based only on a outer hull surface appropriate for visualization of functional data - not an attempt of a complete unfolding of the cerebellum. 
>
> For use of the template and flat map, please cite: 
>
> Diedrichsen, J. (2006). A spatially unbiased atlas template of the human cerebellum.
> Neuroimage.  33(1, 127-138.
>
> Diedrichsen, J. & Zotow, E. (2015). Surface-based display of volume-averaged cerebellar data. PLoS One, 7, e0133402.
>
> For more information, please see: https://www.diedrichsenlab.org/imaging/suit.htm

Both its citations have slips: the 2006 article is in NeuroImage 33(1):127-138, and the 2015
article, "Surface-Based Display of Volume-Averaged Cerebellar Imaging Data", in volume 10 of PLOS
ONE (see References).

## Participants

20 neurologically healthy adults (11 women, 9 men), aged 22 to 45 years (mean 27.25)
(Diedrichsen, 2006). Each had a T1-weighted MPRAGE scan on a 3 T Philips Intera: 1 mm isotropic
voxels, field of view 256 × 256 × 150 mm, TR 8.25 ms, lasting 575 s, with the SENSE factor set
to 1 (k-space fully sampled). The Johns Hopkins School of Medicine Internal Review Board approved
the study. Another 16 adults (6 women, 10 men, aged 18 to 29, mean 23.8) served for
cross-validation.

## Methods

Each scan was aligned to the ICBM152 template with a 12-parameter affine transform. The cerebellum
and brainstem were isolated with an automated algorithm, corrected by hand where necessary, and
the scan was multiplied by the resulting probability map. These images were normalized
nonlinearly (cosine basis functions; SPM2 and the deformations toolbox) to the cerebellum of the
colin27 brain, a single individual. The average of the 20 deformations defined the new space,
unbiased with respect to the group; each scan was resampled into it (trilinear interpolation) and
the images were averaged. This was repeated twice, each time with the new average as the target.
The template measures 14.1 × 9.5 × 8.7 cm; normalization to it uses basis functions down to a
cutoff of 1 cm (Diedrichsen, 2006).

The same paper made a second version, SUIT*, unbiased with respect to the nonlinear normalization
to the ICBM152 template, and recommends SUIT, "because it most closely represents the average size
and geometry of the cerebellum". No source says which of the two the lab's file is; as the only
template the lab distributes, it is presumably SUIT.

Average coordinates in SUIT can be treated as average MNI coordinates (Diedrichsen, 2006). For a
given brain, though, normalizations to SUIT and to the MNI template can differ by up to 1 cm, about
5 mm on average, according to the lab's SUIT page (https://www.diedrichsenlab.org/imaging/suit.htm),
which advises normalizing data and atlas with the same algorithm. The affine alignment had enlarged
the 20 brains by 8% along x, 6% along y and 19% along z on average, so the template is slightly
larger than the average cerebellum. Compared with normalization to the MNI whole-brain template,
normalization to SUIT reduced the spread of individual fissures by 60% and increased peak t values
and the activated volume in the cerebellar cortex by 5 to 15% (Diedrichsen, 2006).

For the flat map, the scans of the same 20 participants were aligned to SUIT and averaged with
Dartel into sharper grey and white matter templates. Surfaces were reconstructed on them with
FreeSurfer, and the outer one, "a hull around the average grey matter body", was inflated and
flattened with Caret (Diedrichsen & Zotow, 2015). It is meant to display data averaged in
volumetric group space.

## Atlases

Diedrichsen2009, the probabilistic atlas of the cerebellum (Diedrichsen et al., 2009), labels 28
lobular compartments, drawn by hand on the scans of 20 other young adults, and the deep cerebellar
nuclei (6 labels), drawn on 7 T scans of 23 participants (Diedrichsen et al., 2011): one
probability map per label and a maximum-probability map.
[docs/atlases/Diedrichsen2009.md](docs/atlases/Diedrichsen2009.md) describes SUIT's copy;
`tf::docs/atlases/Diedrichsen2009.md`, in the TemplateFlow Archive, describes how the atlas was
made and evaluated.

Buckner2011 assigns each cerebellar voxel to the cerebral network, out of 7 or 17, with the most
similar resting-state connectivity, from 1,000 participants (Buckner et al., 2011), in the version
the lab aligned to SUIT; each parcellation comes with a map of the confidence of the assignment.
[docs/atlases/Buckner2011.md](docs/atlases/Buckner2011.md) describes SUIT's copy, and
`tf::docs/atlases/Buckner2011.md` the atlas. Both atlases are also mapped onto the flat map.

## Files

TemplateFlow took the files from the lab's repository in April 2024 (commit 3617b24), whose data
files have not changed since, apart from the name of the T1w. The atlas volumes keep the lab's
values, in RAS orientation, labels as int16 without scaling (uint8 until December 2026;
`scripts/set_storage.py`) and probabilities as float32. The copy of the T1w
made then held only the integer part of the lab's values: 330 distinct values instead of 30,893,
and the 57,707 voxels below 1 had become 0. In December 2026 it was replaced by the lab's file at
commit 6857dfa, as the lab stores it: int16 with `scl_slope` 0.0100635 and `scl_inter` 0, values
from 0 to 329.75 (`scripts/copy_t1w.py`). The same fix added two entries missing from the label
tables of the GIFTI files and corrected slips of the lab's tables (`CHANGES` lists each), and set
the NIfTI sform and qform codes of every image to 5 (template) instead of 4 (MNI152): SUIT space
is not MNI-152 space.
The three GIFTI label files store their labels as int32, the type the GIFTI format sets for
label files, instead of the lab's uint8 (December 2026, `scripts/set_label_int32.py`); their
values are the same.

In TemplateFlow 2.0, the confidence maps of Buckner2011, formerly `stat-confidence_dseg`, are
`stat-confidence_statmap`: silhouette values from -1 to 1, not labels. `stat` and `statmap` are
TemplateFlow names, from the BIDS extension proposal BEP041 and from nilearn. The file the lab
names `tpl-SUIT_sulc.shape.gii` is `curv.shape.gii` here: its GIFTI metadata names its data
"Folding (Mean Curvature)", and the lab's software shows it as the grey underlay of the flat map.

| Files | Content |
|---|---|
| `res-1` `T1w` | The template, at 1 mm (141 × 95 × 87 voxels) |
| `flat.surf.gii` | The flat map: 28,935 vertices, 56,588 triangles |
| `curv.shape.gii` | Mean curvature of the folded cerebellar surface, at each vertex of the flat map |
| `atlas-Buckner2011_seg-{7n,17n}`: `res-1_dseg`, `dseg.tsv`, `dseg.label.gii` | The networks, in the volume and on the flat map, and their table |
| `atlas-Buckner2011_seg-{7n,17n}_res-1_stat-confidence_statmap` | Confidence (silhouette) of each voxel's assignment |
| `atlas-Diedrichsen2009`: `res-1_dseg`, `res-1_probseg`, `dseg.tsv`, `probseg.tsv`, `dseg.label.gii` | Maximum-probability map, 34 probability maps, their tables, the lobules on the flat map |

The lab's repository also holds four deformations to SUIT from its cerebellar-only MNI templates
(`tpl-SUIT_from-*_xfm.nii`), which TemplateFlow does not distribute (templateflow/tpl-SUIT#2).

## License

The template and both atlases are distributed under the Creative Commons Attribution-NonCommercial
3.0 Unported License (`CC-BY-NC-3.0`). `LICENSE` keeps the lab's text, which grants it for "The
SUIT template, associated files and atlases", as the lab's download page does for all its data
sets; the same text then grants permission "to use, copy, modify, and distribute this software
and its documentation for any purpose and without fee", provided that the copyright notice
appears in all copies. The lab's other sources differ. The README at the root of its repository
said, when TemplateFlow took the files in April 2024 (commit 3617b24), that the atlases were
under CC BY-ND (Attribution - No derivatives); since September 2026, it says that they are under
CC BY, unless their paper says otherwise. The lab's Python package SUITPy
(https://github.com/DiedrichsenLab/SUITPy), under the MIT License, ships the flat map and its
curvature file with the same bytes as TemplateFlow's, and does not say whether that license
covers them.

## References

- Buckner RL, Krienen FM, Castellanos A, Diaz JC, Yeo BTT (2011). The organization of the human
  cerebellum estimated by intrinsic functional connectivity. J Neurophysiol 106(5):2322-2345.
  https://doi.org/10.1152/jn.00339.2011
- Diedrichsen J (2006). A spatially unbiased atlas template of the human cerebellum. NeuroImage
  33(1):127-138. https://doi.org/10.1016/j.neuroimage.2006.05.056
- Diedrichsen J, Balsters JH, Flavell J, Cussans E, Ramnani N (2009). A probabilistic MR atlas of
  the human cerebellum. NeuroImage 46(1):39-46. https://doi.org/10.1016/j.neuroimage.2009.01.045
- Diedrichsen J, Maderwald S, Küper M, Thürling M, Rabe K, Gizewski ER, Ladd ME, Timmann D (2011).
  Imaging the deep cerebellar nuclei: A probabilistic atlas and normalization procedure.
  NeuroImage 54(3):1786-1794. https://doi.org/10.1016/j.neuroimage.2010.10.035
- Diedrichsen J, Zotow E (2015). Surface-Based Display of Volume-Averaged Cerebellar Imaging Data.
  PLoS One 10(7):e0133402. https://doi.org/10.1371/journal.pone.0133402
