:order: 1
:nav_title: Vignola Modular Canon
:breadcrumb_title: Vignola Modular Canon
:kicker: Exact Fraction Proportions · 1/3 Pedestal · 1/4 Entablature
:excerpt: Complete exact rational proportions for Vignola's Five Classical Orders in lower shaft radii M (12/18-part module subdivisions, 5/6 shaft taper, and universal 19/12 height law).
:description: Complete exact rational proportions for Vignola's Five Classical Orders in lower shaft radii M (12/18-part module subdivisions, 5/6 shaft taper, and universal 19/12 height law).
:featured_image: /_static/images/vignola_five_orders.svg
:card_image: /_static/images/vignola_five_orders.svg

Vignola (1562) Exact Rational Modular System
============================================

.. rubric:: Exact Fraction Proportions · 1/3 Pedestal · 1/4 Entablature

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

.. figure:: /_static/images/vignola_five_orders.svg
   :alt: Parametric Vignola Five Orders Elevation
   :align: center

   Standalone SVG generated via ``phiarchitect-orders render-svg``. Explore the full 45-component 3D studio and 31 copperplates in `phiarchitect/vignola <https://phiarchitect.github.io/vignola/studies/>`_.
