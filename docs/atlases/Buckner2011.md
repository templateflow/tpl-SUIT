# Buckner2011 in SUIT

`tf::docs/atlases/Buckner2011.md` describes the atlas of Buckner et al. (2011), the parcellations
of the cerebellum into the 7 and the 17 resting-state networks of Yeo et al. (2011), with maps of
the confidence of the assignment. SUIT holds the version the Diedrichsen lab aligned to SUIT: one
parcellation into 7 networks (`seg-7n`) and one into 17 (`seg-17n`), each with its confidence map.

## Files

- `atlas-Buckner2011_seg-{7n,17n}_res-1_dseg.nii.gz`: the parcellations, on the 1 mm grid of the
  template, with 185,346 and 179,026 labelled voxels (the lab's
  `Buckner_2011/atl-Buckner7_space-SUIT_dseg.nii` and `atl-Buckner17_space-SUIT_dseg.nii`).
- `atlas-Buckner2011_seg-{7n,17n}_dseg.tsv`: index, name and colour of the networks (the lab's
  `atl-Buckner7.tsv` and `atl-Buckner17.tsv`). The 7-network colours are those of the authors'
  colour table in FreeSurfer; 15 of the 17-network colours are the lab's own.
- `atlas-Buckner2011_seg-{7n,17n}_dseg.label.gii`: the networks on the 28,935 vertices of the flat
  map (`atl-Buckner7_dseg.label.gii`, `atl-Buckner17_dseg.label.gii`). No vertex carries network 1
  of the 17.
- `atlas-Buckner2011_seg-{7n,17n}_res-1_stat-confidence_statmap.nii.gz`: the confidence maps, in
  float32, each with a JSON sidecar (the lab's `atl-Buckner7_desc-confid_space-SUIT.nii` and
  `atl-Buckner17_desc-confid_space-SUIT.nii`). Before TemplateFlow 2.0 they were named
  `stat-confidence_dseg`.

By 2015, the Diedrichsen lab had written: "With Randy Buckner's permission, we have now prepared a
version of these maps aligned to the SUIT template. While the MNI space alignment used in Buckner et
al. (2011) and SUIT alignment are roughly identical, there are some smaller non-linear differences
between the two templates, which we here corrected for. We have also used a cerebellar mask that is
based on the SUIT isolation, which lies somewhere between the "loose" and the "tight" mask presented
in Buckner et al. (2011)." The lab does not say how it resampled the maps.

The 7-network confidence map holds the authors' silhouettes: each of its 242,938 distinct values
occurs in their loose-mask 7-network confidence map in FreeSurfer's distribution. The 17-network map
shares fewer than 1% of its values with the authors' maps. The two maps range from -0.067 to 0.61 (7
networks) and from -0.075 to 0.59 (17 networks), with medians of 0.23 and 0.17 in the labelled
voxels. The lab's README and atlas description mention only the two parcellations. The confidence
maps do not share the masks of the parcellations: the 7-network map is 0 in 1,418 labelled voxels,
and both maps extend past the labelled voxels. The lab does not say how it made them.

In December 2026, TemplateFlow corrected the lab's tables: the label table of the 17-network GIFTI
file gained Network_17 (2,395 vertices), with the colour of the lab's `atl-Buckner17.lut`;
"Netowrk6" became "Network6"; "Networks_8" and "Networks_9" became "Network_8" and "Network_9",
as the lab's other files name them; and labels 1 and 7 of the 7-network table took the colours of
FreeSurfer's table, #781286 and #cd3e4e, which the lab's other files carry.

The authors distribute their maps through FreeSurfer
(https://surfer.nmr.mgh.harvard.edu/fswiki/CerebellumParcellation_Buckner2011). The Diedrichsen
lab shares its versions, in SUIT space and on its cerebellar-only version of MNI152NLin6Asym, in
its GitHub repository (https://github.com/DiedrichsenLab/cerebellar_atlases, directory
`Buckner_2011/`). TemplateFlow also holds the two parcellations in MNI152NLin6Asym.

## License

CC BY-NC 3.0 (`CC-BY-NC-3.0`; Creative Commons Attribution-NonCommercial 3.0 Unported), which the
lab's `LICENSE` of the template states for "The SUIT template, associated files and atlases".
FreeSurfer's distribution of the authors' maps states no licence. Its text is the template's
`LICENSE`. The README of the lab's atlas collection says that "If not otherwise noted in the
contributing paper, the atlases are distributed under a Creative Commons CC BY (Attribution)
license"; tpl-MNI152NLin6Asym applies CC BY 4.0 to its copies of the lab's maps.

## References

- Buckner RL, Krienen FM, Castellanos A, Diaz JC, Yeo BTT (2011). The organization of the human
  cerebellum estimated by intrinsic functional connectivity. J Neurophysiol 106(5):2322-2345.
  https://doi.org/10.1152/jn.00339.2011
- Yeo BTT, Krienen FM, Sepulcre J, Sabuncu MR, Lashkari D, Hollinshead M, Roffman JL, Smoller JW,
  Zöllei L, Polimeni JR, Fischl B, Liu H, Buckner RL (2011). The organization of the human cerebral
  cortex estimated by intrinsic functional connectivity. J Neurophysiol 106(3):1125-1165.
  https://doi.org/10.1152/jn.00338.2011
