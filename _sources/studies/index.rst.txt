:navigation: header
:order: 25
:nav_title: Studies

=============================================
Parametric Studies & Classification Crosswalk
=============================================

.. rubric:: Exact Rational Vignola Canon, Multi-Master Comparison & Unified Building Taxonomy

Vignola (1562) Exact Modular System
-----------------------------------

In :mod:`phiarchitect.orders.parametric`, every measure of Vignola's *Regola delli cinque ordini d'architettura* is encoded as an exact :class:`fractions.Fraction` multiple of the lower shaft radius ``M`` (with lower diameter ``D = 2M``). Across all five orders, Vignola enforces two exact invariants:

- **Pedestal Height** = ``1/3 × Column Height``
- **Entablature Height** = ``1/4 × Column Height``
- **Complete Order Height** = ``19/12 × Column Height``

.. list-table::
   :header-rows: 1
   :widths: 16 12 14 16 14 14 14

   * - Order
     - Subdivisions
     - Pedestal
     - Column (M / D)
     - Entablature
     - Total Height
     - Taper (Top R)
   * - **Tuscan**
     - 12 parts
     - ``14/3 M``
     - ``14 M`` (``7 D``)
     - ``7/2 M``
     - ``133/6 M``
     - ``5/6 M``
   * - **Doric**
     - 12 parts
     - ``16/3 M``
     - ``16 M`` (``8 D``)
     - ``4 M``
     - ``76/3 M``
     - ``5/6 M``
   * - **Ionic**
     - 18 parts
     - ``6 M``
     - ``18 M`` (``9 D``)
     - ``9/2 M``
     - ``57/2 M``
     - ``5/6 M``
   * - **Corinthian**
     - 18 parts
     - ``20/3 M``
     - ``20 M`` (``10 D``)
     - ``5 M``
     - ``95/3 M``
     - ``5/6 M``
   * - **Composite**
     - 18 parts
     - ``20/3 M``
     - ``20 M`` (``10 D``)
     - ``5 M``
     - ``95/3 M``
     - ``5/6 M``

.. figure:: ../_static/images/vignola_five_orders.svg
   :alt: Parametric Vignola Five Orders Elevation
   :align: center

   Standalone SVG generated via ``phiarchitect-orders render-svg``.

Building Classification Crosswalk
---------------------------------

:mod:`phiarchitect.orders.crosswalk` unites North American elemental/trade specs, European faceted classifications, open BIM IFC classes, Stewart Brand's shearing layers, our twin anchors (``fabrica`` and ``holonica``), and **Library of Congress Classification (LCC)** call numbers:

.. list-table::
   :header-rows: 1
   :widths: 18 14 16 12 12 14 14

   * - Building Domain
     - UniFormat
     - CI/SfB
     - IFC Class
     - Brand 6S
     - Holonica Organ
     - LCC Class
   * - Substructure
     - ``A10``
     - ``(16)``
     - ``IfcFooting``
     - Site / Structure
     - ``skeleton``
     - ``TH2101``
   * - Structural Frame
     - ``B10``
     - ``(28)``
     - ``IfcColumn``
     - Structure
     - ``skeleton``
     - ``NA2810``
   * - Exterior Enclosure
     - ``B20``
     - ``(21)``
     - ``IfcWall``
     - Skin
     - ``skin``
     - ``TH2201``
   * - Roof & Skylights
     - ``B30``
     - ``(27)``
     - ``IfcRoof``
     - Skin
     - ``skin``
     - ``NA2900``
   * - Interior Rooms
     - ``C10``
     - ``(22)``
     - ``IfcSpace``
     - Space Plan
     - ``cavities``
     - ``NA2850 / Z679``
   * - Plumbing Vessels
     - ``D20``
     - ``(52)/(53)``
     - ``IfcPipeSegment``
     - Services
     - ``vessels``
     - ``TH6101``
   * - Ventilation / HVAC
     - ``D30``
     - ``(57)``
     - ``IfcDuctSegment``
     - Services
     - ``lungs``
     - ``TH7005``
   * - Electrical Power
     - ``D50``
     - ``(63)``
     - ``IfcCableSegment``
     - Services
     - ``metabolism``
     - ``TK4001``
   * - Sensing & Controls
     - ``D60``
     - ``(68)``
     - ``IfcSensor``
     - Services
     - ``nervous``
     - ``TJ213``
