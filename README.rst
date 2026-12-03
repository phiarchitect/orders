======================
phi ARCHITECT • orders
======================

**Visit the Online Archive:** `https://phiarchitect.github.io/orders <https://phiarchitect.github.io/orders>`_

.. image:: docsrc/_static/images/vignola_five_orders.svg
   :alt: Vignola 1562 Five Classical Orders Parametric Elevation
   :align: center

Classic architectural orders, measured drawing treatises, building classification systems (SfB, MasterFormat, UniFormat, OmniClass, IFC), urban prescriptions, and exact-rational parametric proportional models — feeding grounded craft in `phiarchitect/fabrica <https://github.com/phiarchitect/fabrica>`_ and living-systems theory in `phiarchitect/holonica <https://github.com/phiarchitect/holonica>`_.

Core Capabilities
-----------------

- **Curated Seed Shelf** (``resources/shelf.json``): 22 foundational works across four pillars (*Classical Orders & Drawing Manuals*, *Compositional Grammars*, *Modern Order & Shearing Layers*, and *Building Classifications & Prescriptions*), tracking 29 drawing plates and primary archival URLs.
- **Rights-Aware Archival Harvester** (``phiarchitect.orders.harvester``): Reproducible SHA-256 verified acquisition into git-ignored ``resources/mirror/`` feeding the GEOMETOR / PHOTON Digital Scriptorium pipeline (``publish folio-ingest`` → multimodal vision → Ink-to-Vector SVG plate capture).
- **Exact-Rational Parametric Orders Engine** (``phiarchitect.orders.parametric``): Encodes Vignola's 1562 *Regola delli cinque ordini* (1/3 pedestal, 1/4 entablature, 12-part and 18-part modules, entasis diminution, and classical moldings) in exact ``fractions.Fraction`` arithmetic, emitting standalone SVG elevation plates and IngeTrazo/BIM JSON specifications.
- **Building Classification Crosswalk** (``phiarchitect.orders.crosswalk``): Aligns UniFormat, CSI MasterFormat, CI/SfB, OmniClass, IFC, Stewart Brand's 6S layers, ``fabrica.TradeDivision``, ``holonica.OrganSystem``, and Library of Congress (``NA``/``TH``) classes.

Quick Start
-----------

.. code-block:: bash

   PYTHONPATH=src python3 -m phiarchitect.orders summary
   PYTHONPATH=src python3 -m phiarchitect.orders order corinthian --module-mm 300 --json
   PYTHONPATH=src python3 -m phiarchitect.orders crosswalk
   PYTHONPATH=src python3 demos/demo.py
