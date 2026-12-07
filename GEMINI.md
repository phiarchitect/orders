# phi ARCHITECT • `orders` (`phiarchitect/orders`)

Classic architectural orders, drawing plate treatises, building classification systems, urban/code prescriptions, and exact-rational parametric proportional engines — bridging historical architectural canons directly into [`phiarchitect/fabrica`](file:///home/phi/PROJECTS/phiarchitect/fabrica/GEMINI.md), [`phiarchitect/holonica`](file:///home/phi/PROJECTS/phiarchitect/holonica/GEMINI.md), [`phiarchitect/mountangel`](file:///home/phi/PROJECTS/phiarchitect/mountangel/GEMINI.md), [`photon-platform/orders`](file:///home/phi/PROJECTS/photon-platform/orders/GEMINI.md), and [`geometor/orders`](file:///home/phi/PROJECTS/geometor/orders/GEMINI.md).

---

## 1. Repository Identity & Shared Orders Protocol

- **Organization**: `phiarchitect` (`phi ARCHITECT`)
- **Package**: `phiarchitect.orders` (`src/phiarchitect/orders/`, Python 3.13 stdlib-only)
- **CLI**: `phiarchitect-orders` (`summary`, `shelf`, `plates`, `harvest-plan`, `order`, `render-svg`, `crosswalk`, `--json`)
- **Cross-Org Peers**: Follows the shared **Orders Protocol v1.0** (`resources/shelf.json` → rights-aware `harvester.py` → `publish folio` scan/drawing capture → exact parametric models) alongside `photon-platform/orders` and `geometor/orders`.

---

## 2. Key Modules & Paths

- `resources/shelf.json` — Master shelf of 22 canonical architectural works and standards across 4 pillars (`classical-orders`, `compositional-grammars`, `living-order-systems`, `building-prescriptions`), including 29 targeted drawing plates and rights classifications.
- `src/phiarchitect/orders/catalog.py` — Typed `ShelfCatalog`, `OrderWork`, and `DrawingPlateSpec` JSON loader and validator.
- `src/phiarchitect/orders/harvester.py` — Polite SHA-256 archival downloader writing raw public-domain / open-standard files into git-ignored `resources/mirror/` and tracked `resources/provenance.json`.
- `src/phiarchitect/orders/parametric.py` — Exact-rational (`fractions.Fraction`) **Vignola (1562) Five Classical Orders** engine (`VIGNOLA_CANON`, `MASTER_HEIGHT_MATRIX`, `CLASSICAL_MOLDINGS`, `entasis_radius`, `export_order_spec`, `render_five_orders_svg`).
- `src/phiarchitect/orders/crosswalk.py` — Building Classification Crosswalk (`BUILDING_CROSSWALK`) uniting UniFormat, CSI MasterFormat, CI/SfB, OmniClass, buildingSMART IFC, Stewart Brand 6S, `fabrica.TradeDivision`, `holonica.OrganSystem`, and Library of Congress `NA`/`TH` classes.
- `docsrc/` — Sphinx Foundation portal documenting the 22-work architectural canon (`docsrc/canon/`), parametric elevation/crosswalk studies (`docsrc/studies/`), usage, and demos.

### Six-Stage Orders Protocol v1.0 (Internal Workflow)

| Stage | Status Tag | Tooling | Gate |
| :--- | :--- | :--- | :--- |
| 0. Discovery & Shelf Entry | `stage_1_cataloged` | `resources/shelf.json` + `catalog.py` | Record title, author, year, pillar, `rights_status`, archival URLs, drawing plates, and parametric objective. |
| 1. Archival Mirroring | `stage_2_mirrored` | `harvester.py` / `clerk gather url` | Mirror PD & open-standard works into git-ignored `resources/mirror/<slug>/` with SHA-256 ledger in `resources/provenance.json`. |
| 2. Folio Ingestion | `stage_2_mirrored` | `publish folio-ingest` + `publish folio-links --optimize-scans` | Render 300-DPI `<NNNN>.png` scans and classify folios/plates in `structure_map.json`. |
| 3. Vision Transcription & Plates | `stage_3_folios_vetted` | Multimodal vision + `publish folio` | Never rely on PDF OCR; calibrate proportional diagrams as `.euclid-graphic` SVGs and artistic plates as `dark-plate` rasters. |
| 4. Codex Compilation | `stage_4_codex_live` | `publish assemble` + `publish build` | Compile multi-track `:layout: book` codices where warranted. |
| 5. Parametric Modeling | `stage_5_parametric_modeled` | `src/phiarchitect/orders/parametric.py` | Encode exact proportional laws, molding profiles, and crosswalks in Python 3.13. |

---

## 3. Guardrails

1. **Exact Rational Precision**: Keep all modular column ratios, subdivisions, entasis laws, and molding proportions exact via `fractions.Fraction` (zero float drift inside proportional definitions; escalate to `SymPy` via `geometor/orders` when irrational roots enter).
2. **Rights Hygiene & Mirror Isolation**: Never commit PDFs or `resources/mirror/` downloads to git. Automated harvesting applies strictly to `public_domain` and `open_standard` works; copyrighted modern standards (CSI, Alexander, Brand, Habraken) are represented through structured metadata, original analytical diagrams, and crosswalks only.
3. **Strict Content / Code Separation**: When primary scans enter the Digital Scriptorium (`publish folio-ingest` → `publish assemble`), keep executable parametric builders in `src/` and `docsrc/studies/` — never inside historical codex folios.
4. **Strict Write Boundary**: Do not modify `photon-platform/publish`, `photon-platform/clerk`, `phiarchitect/fabrica`, or `phiarchitect/holonica` unless explicitly requested.

---

## 4. Verification Commands (Offline Sandbox Safe)

```bash
pytest /home/phi/PROJECTS/phiarchitect/orders/tests -c /home/phi/PROJECTS/phiarchitect/orders/pyproject.toml
ruff check --no-cache /home/phi/PROJECTS/phiarchitect/orders/src /home/phi/PROJECTS/phiarchitect/orders/tests /home/phi/PROJECTS/phiarchitect/orders/demos
publish build --repo /home/phi/PROJECTS/phiarchitect/orders --jobs 4 --json
```
