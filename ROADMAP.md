# Roadmap — `phiarchitect/orders`

## Phase 1 — Foundation & Seed Canon *(Complete)*
- [x] Establish cross-org **Orders Protocol v1.0** (`resources/shelf.json`, typed `catalog.py`, rights-aware `harvester.py`).
- [x] Curate 22 architectural classics & standards across 4 pillars with 29 targeted drawing plates.
- [x] Implement exact-rational **Vignola (1562) Five Orders** parametric engine, classical molding catalog, SVG elevation generator, and Building Classification Crosswalk.
- [x] Compile Sphinx Foundation documentation site via `photon-platform/publish`.

## Phase 2 — Pilot Drawing Treatise Ingestion (Vignola 1562 & Palladio 1570)
- [ ] Harvest high-resolution public-domain plates of Vignola (*Regola delli cinque ordini d'architettura*, 1562) from ETH e-rara / Internet Archive into git-ignored `resources/mirror/`.
- [ ] Ingest plates via `publish folio-ingest` and inspect page-by-page with multimodal vision.
- [ ] Calibrate Plates II–XXXI as interactive `.euclid-graphic` SVGs (`>= 95%` ink overlap) with semantic `:g:` anchors (`pedestal`, `base`, `shaft`, `capital`, `architrave`, `frieze`, `cornice`).
- [ ] Assemble bilingual Italian/English Book Codex (`:layout: book`) via `publish assemble`.

## Phase 3 — Parametric 3D Orders & Multi-Master Synthesis
- [ ] Extend `parametric.py` from Vignola to full proportional profiles for Vitruvius, Serlio, Palladio (Book I + seven room ratios), Perrault (*petit module*), and Gibbs (straightedge-and-compass molding constructions).
- [ ] Emit live 3D parametric meshes (`IfcColumn` + molding sweeps) targeting `phi-WORKS/ingetrazo` and `phi-WORKS/maker` (FreeCAD).
- [ ] Implement parametric urban block generator from *Leyes de Indias* (1573 Ordinances 110–137).
