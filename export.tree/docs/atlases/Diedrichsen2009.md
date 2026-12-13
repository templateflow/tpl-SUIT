# Diedrichsen2009: probabilistic atlas of the cerebellar lobules and nuclei

The probabilistic atlas of the human cerebellum (Diedrichsen et al., 2009) gives, for each voxel
of SUIT space, the probability that it belongs to each of 28 lobular compartments, and, from
Diedrichsen et al. (2011), to each of the deep cerebellar nuclei, with a maximum-probability map
of the 34 labels. The compartments (labels 1 to 28) are lobules I to IV (as one), V, VI, Crus I,
Crus II, VIIb, VIIIa, VIIIb, IX and X, each divided into left and right hemisphere and, for
lobules VI to X, the vermis. The nuclei (labels 29 to 34) are the dentate, interposed and
fastigial nuclei of each side.

## Methods

Lobules: 20 healthy right-handed adults (10 men, 10 women, aged 19 to 27, mean 23.7), none of them
among the participants of SUIT, had a T1-weighted MPRAGE scan with 1 mm voxels: ten on a 3 T
Siemens Trio at Royal Holloway University of London, ten on a 3 T Philips Intera at Johns Hopkins
Medical School. After isolating the cerebellum with the SUIT toolbox, the authors
identified the cerebellar fissures on each scan, using the atlas of one individual by Schmahmann
et al. (2000) as reference, and drew a mask of each lobule over the T1-weighted images in FSLview,
refining them until the authors agreed. The vermis was defined only for lobules VI to X, as the
anterior lobe has no clear boundary between vermis and hemispheres; the anterior lobe was divided
at the midline (Diedrichsen et al., 2009).

The scans were normalized with six methods. This version uses the nonlinear normalization to SUIT
(Diedrichsen, 2006) with the toolbox's defaults under SPM5. Each mask was resliced with the
transform of its scan (trilinear interpolation) and the masks were averaged across participants
into probability maps. The maximum-probability map gives each voxel the compartment of highest
probability, and 0 where that probability is below 0.25.

Nuclei: Diedrichsen et al. (2011) scanned 28 healthy participants and kept 23 (9 men, 14 women,
aged 21 to 61, mean 35.1), with susceptibility-weighted imaging at 7 T (0.5 mm voxels) and a 1 mm
T1-weighted MPRAGE. The nuclei were drawn by hand on the filtered phase images and refined on the
susceptibility-weighted images; the emboliform and globose nuclei were combined as the interposed
nucleus. The drawings were smoothed (1.5 mm FWHM) and binarized without changing their extent,
normalized (among other methods, to SUIT) and averaged into probability maps, which the authors
integrated into the lobular atlas. For their map of the most likely nucleus, they thresholded each
probability map so that the extent of the nucleus matched its average extent in individuals.

In TemplateFlow's files, the maximum-probability map holds the label of highest probability in all
labelled voxels but one. The lobules follow the 0.25 rule exactly; the nuclei do not: 196 voxels of
the interposed and fastigial nuclei carry their label with probabilities of 0.055 to 0.247, and 2
voxels that the rule would give to the dentate nuclei are 0. The lab does not state the thresholds
of this file; these voxels would fit thresholds set by extent, as above. The 34 probabilities add up
to more than 1 in 1,564 voxels. In 442 of them the maps of the nuclei overlap those of the lobules,
and the sums reach 1.19; in the other 1,122 the maps of the lobules alone exceed 1, by at most
0.008, because the probabilities come in steps of 1/255.

## Evaluation

As a measure of overlap, the authors averaged over the cerebellar voxels the probability of the
most probable compartment. It was 75% after normalization to SUIT, against 49% for affine
registration without skull stripping, 57% for the standard nonlinear normalization of SPM5, 61%
for affine registration after skull stripping (FLIRT), 67% for the segmentation and normalization
of SPM5, and 68% for FNIRT (Diedrichsen et al., 2009). For the nuclei, the existing normalization
methods did not give an overlap good enough to study functional specialization within them;
Diedrichsen et al. (2011) proposed a normalization to SUIT that also aligns the dentate nucleus as
seen on T2*-weighted or susceptibility-weighted images.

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
atlas directory of the lab's repository has no licence of its own.

## References

- Diedrichsen J (2006). A spatially unbiased atlas template of the human cerebellum. NeuroImage
  33(1):127-138. https://doi.org/10.1016/j.neuroimage.2006.05.056
- Diedrichsen J, Balsters JH, Flavell J, Cussans E, Ramnani N (2009). A probabilistic MR atlas of
  the human cerebellum. NeuroImage 46(1):39-46. https://doi.org/10.1016/j.neuroimage.2009.01.045
- Diedrichsen J, Maderwald S, Küper M, Thürling M, Rabe K, Gizewski ER, Ladd ME, Timmann D (2011).
  Imaging the deep cerebellar nuclei: A probabilistic atlas and normalization procedure.
  NeuroImage 54(3):1786-1794. https://doi.org/10.1016/j.neuroimage.2010.10.035
- Schmahmann JD, Doyon J, Toga A, Petrides M, Evans A (2000). MRI Atlas of the Human Cerebellum.
  Academic Press, San Diego.
