:order: 2
:nav_title: Building Crosswalk
:breadcrumb_title: Building Crosswalk
:kicker: UniFormat · CI/SfB · IFC · Brand 6S · Holonica · LCC
:excerpt: Maps every physical building domain cleanly across North American UniFormat, European CI/SfB tables, open BIM IFC classes, Stewart Brand's 6S shearing layers, Holonica organs, and Library of Congress schedules.
:description: Maps every physical building domain cleanly across North American UniFormat, European CI/SfB tables, open BIM IFC classes, Stewart Brand's 6S shearing layers, Holonica organs, and Library of Congress schedules.
:featured_image: /_static/images/plates/study_building-classification-crosswalk.svg
:card_image: /_static/images/plates/study_building-classification-crosswalk.svg

Unified Building Classification Crosswalk
=========================================

.. rubric:: UniFormat · CI/SfB · IFC · Brand 6S · Holonica · LCC

:mod:`phiarchitect.orders.crosswalk` unites North American elemental/trade specs, European faceted classifications, open BIM IFC classes, Stewart Brand's shearing layers, our twin anchors (``fabrica`` and ``holonica``), and **Library of Congress Classification (LCC)** call numbers:

.. figure:: /_static/images/plates/study_building-classification-crosswalk.svg
   :alt: Unified Building Classification Crosswalk Matrix
   :align: center

   Faceted building taxonomy alignment bridging physical trades, open BIM entities, and library shelf classes.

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
