# UVConnectome: Aim 1 network explorer

An interactive map of the melanoma–skin cell crosstalk network from Aim 1 of the thesis project "Mapping multicellular interactions in the skin in response to UVB exposure" (Tel Aviv University).

Open the site: https://amitelia.github.io/UVConnectome/

## What it shows
- **Network (version 1w, 8 Dec 2026):** the 589 drawn pairs of the final pair table v17k (865 rows; the other 276 rows, whole-cell lysate only and not annotated secreted, are listed in the Tables tab but not drawn). Pairs where both proteins come from the melanoma cell are shown. Pairs supported only by co-purification are drawn in orange and can be hidden. Modules follow the DREAM challenge rules (Choobdar et al. 2019, PMID 31471613): 30 modules of at least 3 genes and 20 two-gene groups; 11 are named by IPA enrichment (Bonferroni).
- **Transporter/channel layer:** substances drawn as diamonds between the protein that releases them and the protein that acts on or takes them up.
- **Tables:** every row of the final table and every transporter/channel route, with filters.
- **Proteins:** melanoma proteins (surface proteome, or a whole-cell lysate of proteins that can be secreted), plus their binding partners on keratinocytes, T cells, B cells, fibroblasts and macrophages.
- **Links:** each link is a binding pair confirmed in the literature. Its popup gives a quoted sentence (from the abstract, full text, a supplementary table or the PDB entry), the key paper, and the kind of binding with a sketch.
- **Colour views:** origin cell, or the change in expression after UV for melanoma (proteomics), keratinocytes (RNA-seq, acute), fibroblasts (GSE268564, not acute) and lymph-node T and B cells (GSE272861 pseudo-bulk, not acute). An all-cells view shows them together: each partner gets a ring split like its origin-cell pie, one segment per cell type coloured by that cell's UV change, and melanoma proteins are filled by their own UV change.
- **Pathways:** IPA pathway membership, with a choice of IPA run (7 Dec 2026: pair genes, transporter/channel layer proteins, or both).
- **Membrane view:** a toggle that redraws whatever is on screen (a selection, a centred module, a found gene or path; up to 80 proteins) as cells: the melanoma cell in the middle, one membrane arch per neighbour cell type, and the extracellular matrix between them. Each protein is placed by its UniProt subcellular location (membrane protein through the bilayer, secreted in the fluid or ECM; proteins with both forms are drawn twice), its shape shows its role in the binding kind, and its colour is its UV change in that cell. Clicking a line plays an animation of the two proteins binding, with the quote and key paper.
- **Narratives:** the earlier step-by-step narratives are switched off while new ones that include the UV layer are written.

## Files
- `index.html`: the page. It loads Cytoscape.js 3.30.2 and fcose 2.2.0 from the jsDelivr CDN.
- `explorer_data_v17k_final2.json`: the network data (version 1w), built from the final pair table v17k by `build_explorer_data_v17k2.py` (kept in the thesis analysis folder, not in this repo). Older data files are kept for history.

## Status
This is a working draft. The binding kinds (including those set on 8 Dec for pairs new in version 1w), and some key papers marked "Proposed key paper", are still under review. The data is unpublished, so please do not reuse or cite it.

## Publish with GitHub Pages
In the repository, go to Settings → Pages → Build and deployment. Choose "Deploy from a branch", then branch `main`, folder `/ (root)`.
