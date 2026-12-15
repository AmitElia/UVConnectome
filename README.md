# UVConnectome: Aim 1 network explorer

An interactive map of the melanoma–skin cell crosstalk network from Aim 1 of the thesis project "Mapping multicellular interactions in the skin in response to UVB exposure" (Tel Aviv University).

Open the site: https://amitelia.github.io/UVConnectome/

## What it shows
- **Version 2d (15 Dec 2026): easier to read.** Colour means one thing only, the cell type (melanoma brown, keratinocyte orange, fibroblast green, T cell purple, B cell gold, macrophage pink); everything else is black and grey on white, or light grey on dark grey in dark mode. The ±UV views keep the blue-red UV scale. Node, line and module-name sizes follow the zoom, so the whole network stays readable zoomed out and protein names appear as you zoom in. New +, −, Fit buttons, double-click to zoom, a Hide panel button and a PNG export at 4x with the module names. The legend draws every shape and line on screen. Neighbour cells now come from pair table v17q (the neighbour-cell rules re-run on every row, 15 Dec).
- **Network (since version 2c, 14 Dec 2026):** the 1,408 rows of pair table v17p (v17q from version 2d) that are shown by default (binding confirmed, confirmed in the same cell, or enzyme-substrate): 271 melanoma proteins, 630 proteins in all. Class D rows (11,260, weaker evidence) are hidden by default: they are listed in the Tables tab but not drawn. Pairs where both proteins come from the melanoma cell are shown. Enzyme-substrate pairs (activity shown, binding not measured) are drawn as grey dash-dot lines and can be hidden. Modules were rebuilt on 13 Dec with the DREAM challenge rules (Choobdar et al. 2019, PMID 31471613): 43 modules of at least 3 genes and 35 two-gene groups. For now they are named by their main melanoma proteins; IPA enrichment names (Bonferroni) follow after a new IPA run on the 630 network genes.
- **Transporter/channel layer:** substances drawn as diamonds between the protein that releases them and the protein that acts on or takes them up.
- **Tables:** every row of the final table and every transporter/channel route, with filters.
- **Proteins:** melanoma proteins (surface proteome = circle; whole-cell lysate, annotated secreted = square; whole-cell lysate, not annotated secreted = triangle), plus their binding partners on keratinocytes, T cells, B cells, fibroblasts and macrophages.
- **Links:** each link is a binding pair confirmed in the literature. Its popup gives a quoted sentence (from the abstract, full text, a supplementary table or the PDB entry), the key paper, and the kind of binding with a sketch. Kinds follow the 14 Dec scheme: the three CellChatDB categories (secreted signalling, ECM-receptor, cell-cell contact; Jin et al. 2021, PMID 33597522) plus three groups from the OmniPath intercell roles and locations (extracellular enzyme, extracellular complex, not between cells; Türei et al. 2021, PMID 33749993).
- **Colour views:** origin cell, or the change in expression after UV for melanoma (proteomics), keratinocytes (RNA-seq, acute), fibroblasts (GSE268564, not acute) and lymph-node T and B cells (GSE272861 pseudo-bulk, not acute). An all-cells view shows them together: each partner gets a ring split like its origin-cell pie, one segment per cell type coloured by that cell's UV change, and melanoma proteins are filled by their own UV change.
- **Pathways:** IPA pathway membership, with a choice of IPA run (7 Dec 2026: pair genes, transporter/channel layer proteins, or both).
- **Membrane view:** a toggle that redraws whatever is on screen (a selection, a centred module, a found gene or path; up to 80 proteins) as cells: the melanoma cell in the middle, one membrane arch per neighbour cell type, and the extracellular matrix between them. Each protein is placed by its UniProt subcellular location (membrane protein through the bilayer, secreted in the fluid or ECM; proteins with both forms are drawn twice), its shape shows its role in the binding kind, and its colour is its UV change in that cell. Clicking a line plays an animation of the two proteins binding, with the quote and key paper.
- **Narratives:** the earlier step-by-step narratives are switched off while new ones that include the UV layer are written.

## Files
- `index.html`: the page. It loads Cytoscape.js 3.30.2 and fcose 2.2.0 from the jsDelivr CDN.
- `explorer_data_v17q.json`: the network data (version 2d): version 2c data with the neighbour cells of pair table v17q, made by `build_explorer_data_v17q.py`.
- `explorer_data_v17p3.json`: the network data of version 2c, built from pair table v17p by `build_explorer_data_v17p.py`, `build_explorer_data_v17p2.py` (key-paper titles) and `build_explorer_data_v17p3.py` (binding kinds of the 14 Dec scheme) (kept in the thesis analysis folder, not in this repo). Older data files, such as `explorer_data_v17p2.json` (version 2b) and `explorer_data_v17k_final2.json` (version 1w-1z3), are kept for history.

## Status
This is a working draft. The binding kinds (14 Dec scheme) are still under review. Some key papers are marked "Proposed key paper". The data is unpublished, so please do not reuse or cite it.

## Publish with GitHub Pages
In the repository, go to Settings → Pages → Build and deployment. Choose "Deploy from a branch", then branch `main`, folder `/ (root)`.
