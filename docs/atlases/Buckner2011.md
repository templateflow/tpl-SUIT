# Buckner2011: resting-state networks of the cerebellum

Buckner et al. (2011) assigned each voxel of the cerebellum to the cerebral network, out of the 7
or the 17 networks of Yeo et al. (2011), with the most similar pattern of resting-state functional
connectivity, from the data of 1,000 participants. This is the version the Diedrichsen lab aligned
to SUIT: one parcellation into 7 networks (`seg-7n`) and one into 17 (`seg-17n`), each with a map
of the confidence of the assignment.

## Methods

The participants were 1,000 clinically normal, English-speaking young adults, scanned during
eyes-open rest on matched 3 T Siemens Tim Trio scanners and divided into a discovery and a
replication sample (mean age 21.3 years in both; 42.6% and 42.8% male). The functional images
(gradient-echo EPI, TR 3,000 ms, TE 30 ms, flip angle 85°, 3 mm voxels) covered the whole brain,
cerebellum included. For each cerebellar voxel, the authors estimated its profile of connectivity
to 1,175 cortical regions, and a winner-take-all algorithm assigned it to one cerebral network
(Buckner et al., 2011). The authors' maps are in the MNI152 space of FSL.

By 2015, the Diedrichsen lab had written: "With Randy Buckner's permission, we have now prepared a
version of these maps aligned to the SUIT template. While the MNI space alignment used in Buckner et
al. (2011) and SUIT alignment are roughly identical, there are some smaller non-linear differences
between the two templates, which we here corrected for. We have also used a cerebellar mask that is
based on the SUIT isolation, which lies somewhere between the "loose" and the "tight" mask presented
in Buckner et al. (2011)." The lab does not say how it resampled the maps.

The confidence maps hold, for each voxel, the silhouette of its assignment (Buckner et al., 2011,
Fig. 10): how similar its connectivity profile is to those of its network, compared with the next
closest network. Silhouettes lie between -1 and 1; the larger, the more confident the assignment,
and a negative value means that the voxel is on average closer to the next closest network (Yeo et
al., 2011). Regions near network boundaries are less confident. Here they range from -0.067 to
0.61 (7 networks) and from -0.075 to 0.59 (17 networks), with medians of 0.23 and 0.17 in the
labelled voxels. The lab's README and atlas description mention only the two parcellations.

The confidence maps do not share the masks of the parcellations: the 7-network map is 0 in 1,418
labelled voxels, and both maps extend past the labelled voxels. The lab does not say how it made
them.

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
FreeSurfer's distribution of the authors' maps states no licence.

## References

- Buckner RL, Krienen FM, Castellanos A, Diaz JC, Yeo BTT (2011). The organization of the human
  cerebellum estimated by intrinsic functional connectivity. J Neurophysiol 106(5):2322-2345.
  https://doi.org/10.1152/jn.00339.2011
- Yeo BTT, Krienen FM, Sepulcre J, Sabuncu MR, Lashkari D, Hollinshead M, Roffman JL, Smoller JW,
  Zöllei L, Polimeni JR, Fischl B, Liu H, Buckner RL (2011). The organization of the human cerebral
  cortex estimated by intrinsic functional connectivity. J Neurophysiol 106(3):1125-1165.
  https://doi.org/10.1152/jn.00338.2011
