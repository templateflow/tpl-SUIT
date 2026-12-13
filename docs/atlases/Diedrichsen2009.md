# Diedrichsen2009 in SUIT

`tf::docs/atlases/Diedrichsen2009.md` describes the probabilistic atlas of the cerebellar lobules
(Diedrichsen et al., 2009) and nuclei (Diedrichsen et al., 2011). The version in SUIT most likely
uses the nonlinear normalization to SUIT (Diedrichsen, 2006) with the toolbox's defaults under SPM5,
the method Diedrichsen et al. (2009) describe for it.

## Files

- `atlas-Diedrichsen2009_res-1_dseg.nii.gz`: the maximum-probability map, on the 1 mm grid of the
  template (the lab's `Diedrichsen_2009/atl-Anatom_space-SUIT_dseg.nii`).
- `atlas-Diedrichsen2009_res-1_probseg.nii.gz`: the 34 probability maps, in label order
  (`atl-Anatom_space-SUIT_probseg.nii`).
- `atlas-Diedrichsen2009_dseg.tsv`: index, name and colour of the 34 labels (the lab's
  `atl-Anatom.tsv`). `atlas-Diedrichsen2009_probseg.tsv`, added in TemplateFlow 2.0, gives the same
  rows for the 34 probability maps.
- `atlas-Diedrichsen2009_dseg.label.gii`: the lobules on the 28,935 vertices of the flat map
  (`atl-Anatom_dseg.label.gii`). The nuclei are not on the surface, and no vertex carries
  Vermis_CrusI (label 9, 27 voxels in the volume). Its label table lacked Right_X (label 28,
  190 vertices) until December 2026, when TemplateFlow added it with the colour of the lab's
  `atl-Anatom.lut`.

In TemplateFlow's files, the maximum-probability map holds a label of highest probability in every
labelled voxel (in 92 of them, two labels tie). The lobules follow the 0.25 rule of Diedrichsen et
al. (2009) exactly; the nuclei do not: 196 voxels of the interposed and fastigial nuclei carry their
label with probabilities of 0.055 to 0.247, and 2 voxels that the rule would give to the dentate
nuclei are 0. The lab does not state the thresholds of this file; these voxels would fit thresholds
set by extent, as Diedrichsen et al. (2011) describe for the nuclei. The 34 probabilities add up to
more than 1 in 1,564 voxels. In 442 of them the maps of the nuclei overlap those of the lobules, and
the sums reach 1.19; in the other 1,122 the maps of the lobules alone exceed 1, by at most 0.008,
because the probabilities come in steps of 1/255.

The lab shares the atlas, in SUIT space and on its cerebellar-only versions of MNI152NLin6Asym and
MNI152NLin2009cSym, in its GitHub repository (https://github.com/DiedrichsenLab/cerebellar_atlases,
directory `Diedrichsen_2009/`), and the repository of its SUIT toolbox
(https://github.com/jdiedrichsen/suit) holds the atlas's labels on the flat map; its page
https://www.diedrichsenlab.org/imaging/propatlas.htm offers, after registration, versions for other
normalization methods. TemplateFlow's MNI152NLin6Asym also holds its maximum-probability map and
table.

## License

CC BY-NC 3.0 (`CC-BY-NC-3.0`; Creative Commons Attribution-NonCommercial 3.0 Unported), which the
lab's `LICENSE` of the template states for "The SUIT template, associated files and atlases". The
atlas directory of the lab's repository has no licence of its own. Its text is the template's
`LICENSE`. The README of the lab's atlas collection says that "If not otherwise noted in the
contributing paper, the atlases are distributed under a Creative Commons CC BY (Attribution)
license"; tpl-MNI152NLin6Asym applies CC BY 4.0 to its copy of the atlas.

## References

- Diedrichsen J (2006). A spatially unbiased atlas template of the human cerebellum. NeuroImage
  33(1):127-138. https://doi.org/10.1016/j.neuroimage.2006.05.056
- Diedrichsen J, Balsters JH, Flavell J, Cussans E, Ramnani N (2009). A probabilistic MR atlas of
  the human cerebellum. NeuroImage 46(1):39-46. https://doi.org/10.1016/j.neuroimage.2009.01.045
- Diedrichsen J, Maderwald S, Küper M, Thürling M, Rabe K, Gizewski ER, Ladd ME, Timmann D (2011).
  Imaging the deep cerebellar nuclei: A probabilistic atlas and normalization procedure.
  NeuroImage 54(3):1786-1794. https://doi.org/10.1016/j.neuroimage.2010.10.035
