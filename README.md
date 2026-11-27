# Carto SEM · nanoindentation In718 1080 °C 5 min

Interactive map of a 300 × 300 nanoindentation grid (2 µm pitch, 90 000 CSM tests, FemtoTools FT-NMT04) on Inconel 718 annealed 5 min at 1080 °C:
BSE / SE overview and high-resolution tiles, EBSD grain and Σ3 twin boundaries registered on the SEM images, corrected hardness map,
and load–displacement, H–h and Er–h curves of the 7 701 indents inside and within 10 µm of the high-resolution tiles (1 417 in `curves.json`, the others in 10×10-indent blocks under `curves_ext/`, loaded on click).

**Live page:** https://rxzh.github.io/carto-sem-in718/

## Data processing (summary)

- Contact point: power law F = K (h − h0)² fitted on Force A ≤ 30 % of Fmax (loading phases).
- Tip wear: α(k) = 1 + 0.0565 (k / 89 999)^0.1928 over the acquisition index k; H / α, Er / √α.
- H and Er per indent: mean over contact depths 0.147–0.177 µm.
- Indent lattice detected on the BSE overview (0.236235 µm / px); EBSD boundaries (0.4 µm) registered by thin-plate-spline on BSE edges,
  then hand-corrected (configuration `latest`: 92 boundary arcs, 10 tile offsets).

## Files

| file | content |
|---|---|
| `index.html` | the page (OpenSeadragon 4.1.0 from cdnjs, local fallback in `vendor/`) |
| `layers.json` | image layers and their position on the map |
| `img/` | SEM images (JPEG) |
| `grid.json` | indent lattice, hardness, Er, grain id, boundary distance per indent (base64 arrays) |
| `gb_vec.json` | boundary polylines (class 0 general, 1 Σ3) in map px, per-grain statistics |
| `curves.json` | curves of the indents inside the high-resolution tiles (± 1 indent) |
| `curves_ext/` | curves of the other indents within 10 µm of a tile, one file per 10×10-indent block, `index.json` lists the keys |
| `hardness.png`, `labels.png`, `grid_edge.png` | hardness map, grain labels (R + 256 G), indented-area edge |
| `configs.json` | boundary / tile edits; the configuration named `latest` (or the starred one) opens by default |

Open locally with any static server, e.g. `python3 -m http.server` in this folder (opening `index.html` by double-click blocks the JSON loads).

## Editing outside claude.ai

The edit mode (key E) works here too, but saves only in the visitor's browser. Use “Exporter JSON” to share an edit.
Shared, persistent configurations live in the private working copy; they reach this repository at each sync.
The reference configuration `latest` is locked (🔒): visitors cannot overwrite, rename or delete it, and saving under the name `latest` stores a copy under another name. In the working copy the same protection is enforced server-side: only the owner can write configurations.

## Sync procedure (claude.ai artifact ⇄ this repository)

This folder is the single source. For any change:

1. Edit the files here.
2. Publish the artifact from these same files (Claude: Artifact publish of `index.html` with the changed files in `files`, without `capabilities` or `icon`).
3. Dump the artifact DB collection `configs` (Claude: ArtifactData list `configs` with `out_dir`), then `python3 tools/dump_configs.py <out_dir>`.
4. Check: `shasum -a 256` of the local files equals the artifact file listing.
5. `git commit` and `git push`; GitHub Pages redeploys within a minute.

## Citation / Zenodo

`CITATION.cff` and `.zenodo.json` are ready for the GitHub–Zenodo integration (enable the repository on zenodo.org, then publish a GitHub release to mint a DOI).
**Before the first release:** fill in the author list and choose a licence (both are left open on purpose).
