:navigation: header
:order: 15
:nav_title: Process

================================================
Gathering, Drawing Capture & Parametric Process
================================================

.. rubric:: Shared Cross-Org Orders Protocol v1.0 — From Primary Archival Scans to Executable Models

Every organization's ``orders`` repository (``phiarchitect/orders``, ``photon-platform/orders``, and ``geometor/orders``) follows one repeatable **6-stage Digital Scriptorium & Parametric Pipeline** built on ``photon-platform/clerk`` and ``photon-platform/publish``.

The Six Lifecycle Stages
------------------------

.. list-table::
   :header-rows: 1
   :widths: 16 20 24 40

   * - Stage
     - Status Tag
     - Primary Tooling
     - Deliverable & Verification Gate
   * - **0. Discovery & Shelf Entry**
     - ``stage_1_cataloged``
     - ``resources/shelf.json`` + ``catalog.py``
     - Register canonical title, native title, author, year, pillar, ``rights_status``, verified archive URLs, targeted drawing plates, and parametric model objective.
   * - **1. Archival Mirroring**
     - ``stage_2_mirrored``
     - ``harvester.py`` / ``clerk gather url``
     - Mirror public-domain & open-standard primary sources into git-ignored ``resources/mirror/<slug>/`` with SHA-256 checksums persisted in ``resources/provenance.json``.
   * - **2. Folio Ingestion**
     - ``stage_2_mirrored``
     - ``publish folio-ingest`` + ``publish folio-links --optimize-scans``
     - Render 300-DPI lossless ``<NNNN>.png`` scans and classify 100% of folios, text pages, tables, and plates in ``structure_map.json``.
   * - **3. Vision Transcription & Drawing Capture**
     - ``stage_3_folios_vetted``
     - Multimodal vision + ``publish folio``
     - **Never rely on PDF OCR.** Transcribe primary witnesses via vision. Capture proportional plates, molding constructions, and diagrams as calibrated interactive ``.euclid-graphic`` SVGs (``>= 95%`` ink overlap); preserve artistic copperplates/woodcuts as inverted dark-plate rasters (``:media_style: dark-plate``).
   * - **4. Codex Compilation**
     - ``stage_4_codex_live``
     - ``publish assemble`` + ``publish build``
     - Compile multi-track ``:layout: book`` codices (original language + direct-voice English translation + ``summary.rst`` + ``notes.rst``). Graduate major multi-volume treatises to dedicated author repos once warranted.
   * - **5. Parametric Modeling**
     - ``stage_5_parametric_modeled``
     - ``src/*/orders/parametric.py`` + ``docsrc/studies/``
     - Strict content/code separation: encode the treatise's exact proportional rules, molding geometry, or taxonomy syntax in executable Python 3.13 generating SVGs, JSON specs, and live crosswalks.

Rights Hygiene & Source Policy
------------------------------

- **``public_domain``** *(Vitruvius, Serlio, Vignola, Palladio, Perrault, Gibbs, Durand, Owen Jones, Leyes de Indias)*: Cleared for automated mirroring, 300-DPI folio ingestion, full transcription, and Ink-to-Vector plate calibration.
- **``open_standard``** *(buildingSMART IFC, Mount Angel reconstruction)*: Cleared for direct specification harvesting and machine-readable schema imports.
- **``copyrighted_reference``** *(CSI MasterFormat, OmniClass, Christopher Alexander, Stewart Brand, Habraken, Le Corbusier)*: Never mirrored as raw PDFs. Represented strictly through structured metadata, original analytical diagrams, and comparative crosswalk tables.
