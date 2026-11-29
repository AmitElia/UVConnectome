# UVConnectome: Aim 1 network explorer

An interactive map of the melanoma–skin cell crosstalk network from Aim 1 of the thesis project "Mapping multicellular interactions in the skin in response to UVB exposure" (Tel Aviv University).

Open the site: https://amitelia.github.io/UVConnectome/

## What it shows
- **Network:** 298 proteins and 329 links (pair table v17c, 29 Nov 2026), grouped into 49 modules (23 modules and 26 small groups).
- **Proteins:** melanoma proteins (surface proteome, or a whole-cell lysate of proteins that can be secreted), plus their binding partners on keratinocytes, T cells, B cells, fibroblasts and macrophages.
- **Links:** each link is a binding pair confirmed in the literature. Its popup gives a quoted sentence (from the abstract, full text, a supplementary table or the PDB entry), the key paper, and the kind of binding with a sketch.
- **Colour views:** origin cell, or the change in expression after UV for melanoma (proteomics), keratinocytes (RNA-seq, acute), fibroblasts (GSE268564, not acute) and lymph-node T and B cells (GSE272861 pseudo-bulk, not acute). An all-cells view shows them together: each partner gets a ring split like its origin-cell pie, one segment per cell type coloured by that cell's UV change, and melanoma proteins are filled by their own UV change.
- **Pathways:** IPA pathway membership (CA4c).

## Files
- `index.html`: the page. It loads Cytoscape.js 3.30.2 and fcose 2.2.0 from the jsDelivr CDN.
- `explorer_data_v17c.json`: the network data, built from pair table v17c by `build_explorer_data_v17b.py` + `build_explorer_data_v17c.py` (kept in the thesis analysis folder, not in this repo). Older data files are kept for history.

## Status
This is a working draft. The binding kinds, and some key papers marked "Proposed key paper", are still under review. The data is unpublished, so please do not reuse or cite it.

## Publish with GitHub Pages
In the repository, go to Settings → Pages → Build and deployment. Choose "Deploy from a branch", then branch `main`, folder `/ (root)`.
