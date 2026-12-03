"""Unit tests for phiarchitect.orders shelf, Vignola parametric canon, and crosswalk."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from fractions import Fraction

import pytest

from phiarchitect.orders import (
    BUILDING_CROSSWALK,
    CLASSICAL_MOLDINGS,
    MASTER_HEIGHT_MATRIX,
    VIGNOLA_CANON,
    ClassicalOrder,
    compute_order_dimensions,
    entasis_radius,
    export_order_spec,
    load_shelf,
    lookup_by_ifc,
    lookup_by_organ,
    plan_harvest,
    render_five_orders_svg,
)
from phiarchitect.orders.app import run


def test_shelf_loads_and_validates() -> None:
    """Verify resources/shelf.json loads with valid pillars, stages, and harvestable works."""
    shelf = load_shelf()
    summary = shelf.summary()
    assert shelf.imprint.org == "phiarchitect"
    assert summary["work_count"] >= 20
    assert summary["plate_count"] >= 20
    assert summary["harvestable_count"] >= 10
    vignola = shelf.get("vignola-regola-cinque-ordini")
    assert vignola is not None
    assert vignola.harvestable is True
    alexander = shelf.get("alexander-nature-of-order")
    assert alexander is not None
    assert alexander.harvestable is False


def test_vignola_canonical_ratios_exact() -> None:
    """Verify Vignola's 1/3 pedestal and 1/4 entablature structural laws across all five orders."""
    for order, props in VIGNOLA_CANON.items():
        assert props.pedestal_height * 3 == props.column_height, f"{order} pedestal != 1/3 column"
        assert props.entablature_height * 4 == props.column_height, (
            f"{order} entablature != 1/4 column"
        )
        assert props.total_height == props.column_height * Fraction(19, 12)


def test_entasis_and_dimensions() -> None:
    """Verify Vignola entasis lower-third cylinder and upper-two-thirds rational taper."""
    assert entasis_radius(ClassicalOrder.DORIC, Fraction(0, 1)) == Fraction(1, 1)
    assert entasis_radius(ClassicalOrder.DORIC, Fraction(1, 3)) == Fraction(1, 1)
    assert entasis_radius(ClassicalOrder.DORIC, Fraction(1, 1)) == Fraction(5, 6)
    mid = entasis_radius(ClassicalOrder.DORIC, Fraction(2, 3))
    assert Fraction(5, 6) < mid < Fraction(1, 1)
    with pytest.raises(ValueError):
        entasis_radius(ClassicalOrder.DORIC, Fraction(3, 2))

    dims = compute_order_dimensions(ClassicalOrder.IONIC, Fraction(300, 1))
    assert dims.column_mm == Fraction(5400, 1)
    assert dims.pedestal_mm == Fraction(1800, 1)
    assert dims.entablature_mm == Fraction(1350, 1)


def test_svg_output_is_well_formed_xml() -> None:
    """Verify rendered SVG parses cleanly with xml.etree.ElementTree and contains all 5 orders."""
    svg = render_five_orders_svg(equal_module=True)
    root = ET.fromstring(svg)
    assert root.tag.endswith("svg")
    for order in ClassicalOrder:
        assert f'id="order-{order.value}"' in svg


def test_crosswalk_and_cli() -> None:
    """Verify building classification crosswalk, moldings, harvest plan, and CLI smoke calls."""
    assert len(CLASSICAL_MOLDINGS) == 8
    assert len(MASTER_HEIGHT_MATRIX) >= 5
    assert len(BUILDING_CROSSWALK) >= 8
    assert lookup_by_ifc("IfcColumn")[0].holonica_organ == "skeleton"
    assert len(lookup_by_organ("skin")) >= 2
    assert len(plan_harvest()) >= 10
    spec = export_order_spec(ClassicalOrder.TUSCAN, Fraction(250, 1))
    assert spec["ifc_class"] == "IfcColumn"
    assert run(["summary", "--json"]) == 0
    assert run(["order", "doric", "--json"]) == 0
