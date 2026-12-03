"""Exact-rational parametric classical architectural order engine (Vignola 1562 & comparative)."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from fractions import Fraction
from typing import Any
from xml.sax.saxutils import escape

__all__ = [
    "CLASSICAL_MOLDINGS",
    "MASTER_HEIGHT_MATRIX",
    "VIGNOLA_CANON",
    "ClassicalOrder",
    "MoldingProfile",
    "OrderDimensions",
    "OrderProportions",
    "compute_order_dimensions",
    "entasis_radius",
    "export_order_spec",
    "render_five_orders_svg",
]


class ClassicalOrder(StrEnum):
    """The five canonical classical orders codified by Serlio, Vignola, and Palladio."""

    TUSCAN = "tuscan"
    DORIC = "doric"
    IONIC = "ionic"
    CORINTHIAN = "corinthian"
    COMPOSITE = "composite"


@dataclass(frozen=True, slots=True)
class MoldingProfile:
    """Parametric geometric specification of a canonical classical molding."""

    name: str
    latin_greek_root: str
    curve_type: str
    projection_ratio: Fraction
    structural_role: str
    compass_rule: str


@dataclass(frozen=True, slots=True)
class OrderProportions:
    """Exact rational modular proportions of a Vignola classical order.

    All vertical and radial measures are expressed in exact :class:`fractions.Fraction`
    multiples of the module ``M`` (equal to the lower column shaft radius, so diameter ``D = 2M``).
    Vignola's canonical structural law sets pedestal = ``1/3`` column height and
    entablature = ``1/4`` column height (yielding a ``4 : 12 : 3`` cadence = 19 parts).
    """

    order: ClassicalOrder
    parts_per_module: int
    pedestal_plinth: Fraction
    pedestal_dado: Fraction
    pedestal_cap: Fraction
    column_base: Fraction
    column_shaft: Fraction
    column_capital: Fraction
    entablature_architrave: Fraction
    entablature_frieze: Fraction
    entablature_cornice: Fraction
    upper_shaft_radius: Fraction = Fraction(5, 6)
    intercolumniation_modules: Fraction = Fraction(9, 2)

    @property
    def pedestal_height(self) -> Fraction:
        """Total pedestal height in modules ``M``."""
        return self.pedestal_plinth + self.pedestal_dado + self.pedestal_cap

    @property
    def column_height(self) -> Fraction:
        """Total column height (base + shaft + capital) in modules ``M``."""
        return self.column_base + self.column_shaft + self.column_capital

    @property
    def entablature_height(self) -> Fraction:
        """Total entablature height (architrave + frieze + cornice) in modules ``M``."""
        return (
            self.entablature_architrave
            + self.entablature_frieze
            + self.entablature_cornice
        )

    @property
    def total_height(self) -> Fraction:
        """Combined pedestal + column + entablature height in modules ``M``."""
        return self.pedestal_height + self.column_height + self.entablature_height

    @property
    def column_diameters(self) -> Fraction:
        """Column slenderness expressed in lower shaft diameters ``D = 2M``."""
        return self.column_height / Fraction(2)


@dataclass(frozen=True, slots=True)
class OrderDimensions:
    """Scaled physical dimensions for a classical order at a chosen module ``M`` (in mm)."""

    order: ClassicalOrder
    module_mm: Fraction
    pedestal_mm: Fraction
    base_mm: Fraction
    shaft_mm: Fraction
    capital_mm: Fraction
    architrave_mm: Fraction
    frieze_mm: Fraction
    cornice_mm: Fraction
    lower_diameter_mm: Fraction
    upper_diameter_mm: Fraction

    @property
    def column_mm(self) -> Fraction:
        """Scaled column height in millimeters."""
        return self.base_mm + self.shaft_mm + self.capital_mm

    @property
    def entablature_mm(self) -> Fraction:
        """Scaled entablature height in millimeters."""
        return self.architrave_mm + self.frieze_mm + self.cornice_mm

    @property
    def total_height_mm(self) -> Fraction:
        """Scaled complete order height in millimeters."""
        return self.pedestal_mm + self.column_mm + self.entablature_mm


# Vignola (1562), Regola delli cinque ordini d'architettura:
# Exact modular rules (M = 1/2 lower diameter; Pedestal = 1/3 Column; Entablature = 1/4 Column).
VIGNOLA_CANON: dict[ClassicalOrder, OrderProportions] = {
    ClassicalOrder.TUSCAN: OrderProportions(
        order=ClassicalOrder.TUSCAN,
        parts_per_module=12,
        pedestal_plinth=Fraction(1, 2),
        pedestal_dado=Fraction(11, 3),
        pedestal_cap=Fraction(1, 2),
        column_base=Fraction(1, 1),
        column_shaft=Fraction(12, 1),
        column_capital=Fraction(1, 1),
        entablature_architrave=Fraction(1, 1),
        entablature_frieze=Fraction(7, 6),
        entablature_cornice=Fraction(4, 3),
        upper_shaft_radius=Fraction(5, 6),
        intercolumniation_modules=Fraction(23, 4),
    ),
    ClassicalOrder.DORIC: OrderProportions(
        order=ClassicalOrder.DORIC,
        parts_per_module=12,
        pedestal_plinth=Fraction(5, 6),
        pedestal_dado=Fraction(4, 1),
        pedestal_cap=Fraction(1, 2),
        column_base=Fraction(1, 1),
        column_shaft=Fraction(14, 1),
        column_capital=Fraction(1, 1),
        entablature_architrave=Fraction(1, 1),
        entablature_frieze=Fraction(3, 2),
        entablature_cornice=Fraction(3, 2),
        upper_shaft_radius=Fraction(5, 6),
        intercolumniation_modules=Fraction(11, 2),
    ),
    ClassicalOrder.IONIC: OrderProportions(
        order=ClassicalOrder.IONIC,
        parts_per_module=18,
        pedestal_plinth=Fraction(5, 6),
        pedestal_dado=Fraction(9, 2),
        pedestal_cap=Fraction(2, 3),
        column_base=Fraction(1, 1),
        column_shaft=Fraction(49, 3),
        column_capital=Fraction(2, 3),
        entablature_architrave=Fraction(5, 4),
        entablature_frieze=Fraction(3, 2),
        entablature_cornice=Fraction(7, 4),
        upper_shaft_radius=Fraction(5, 6),
        intercolumniation_modules=Fraction(9, 2),
    ),
    ClassicalOrder.CORINTHIAN: OrderProportions(
        order=ClassicalOrder.CORINTHIAN,
        parts_per_module=18,
        pedestal_plinth=Fraction(5, 6),
        pedestal_dado=Fraction(31, 6),
        pedestal_cap=Fraction(2, 3),
        column_base=Fraction(1, 1),
        column_shaft=Fraction(50, 3),
        column_capital=Fraction(7, 3),
        entablature_architrave=Fraction(3, 2),
        entablature_frieze=Fraction(3, 2),
        entablature_cornice=Fraction(2, 1),
        upper_shaft_radius=Fraction(5, 6),
        intercolumniation_modules=Fraction(9, 2),
    ),
    ClassicalOrder.COMPOSITE: OrderProportions(
        order=ClassicalOrder.COMPOSITE,
        parts_per_module=18,
        pedestal_plinth=Fraction(5, 6),
        pedestal_dado=Fraction(31, 6),
        pedestal_cap=Fraction(2, 3),
        column_base=Fraction(1, 1),
        column_shaft=Fraction(50, 3),
        column_capital=Fraction(7, 3),
        entablature_architrave=Fraction(3, 2),
        entablature_frieze=Fraction(3, 2),
        entablature_cornice=Fraction(2, 1),
        upper_shaft_radius=Fraction(5, 6),
        intercolumniation_modules=Fraction(9, 2),
    ),
}


# Comparative column slenderness in lower shaft diameters (D = 2M) across classical masters.
MASTER_HEIGHT_MATRIX: dict[str, dict[ClassicalOrder, Fraction]] = {
    "Serlio (1537)": {
        ClassicalOrder.TUSCAN: Fraction(6, 1),
        ClassicalOrder.DORIC: Fraction(7, 1),
        ClassicalOrder.IONIC: Fraction(8, 1),
        ClassicalOrder.CORINTHIAN: Fraction(9, 1),
        ClassicalOrder.COMPOSITE: Fraction(10, 1),
    },
    "Vignola (1562)": {
        ClassicalOrder.TUSCAN: Fraction(7, 1),
        ClassicalOrder.DORIC: Fraction(8, 1),
        ClassicalOrder.IONIC: Fraction(9, 1),
        ClassicalOrder.CORINTHIAN: Fraction(10, 1),
        ClassicalOrder.COMPOSITE: Fraction(10, 1),
    },
    "Palladio (1570)": {
        ClassicalOrder.TUSCAN: Fraction(7, 1),
        ClassicalOrder.DORIC: Fraction(8, 1),
        ClassicalOrder.IONIC: Fraction(9, 1),
        ClassicalOrder.CORINTHIAN: Fraction(19, 2),
        ClassicalOrder.COMPOSITE: Fraction(10, 1),
    },
    "Scamozzi (1615)": {
        ClassicalOrder.TUSCAN: Fraction(15, 2),
        ClassicalOrder.DORIC: Fraction(17, 2),
        ClassicalOrder.IONIC: Fraction(35, 4),
        ClassicalOrder.CORINTHIAN: Fraction(10, 1),
        ClassicalOrder.COMPOSITE: Fraction(39, 4),
    },
    "Perrault (1683)": {
        ClassicalOrder.TUSCAN: Fraction(22, 3),
        ClassicalOrder.DORIC: Fraction(8, 1),
        ClassicalOrder.IONIC: Fraction(26, 3),
        ClassicalOrder.CORINTHIAN: Fraction(28, 3),
        ClassicalOrder.COMPOSITE: Fraction(10, 1),
    },
    "Chambers (1759)": {
        ClassicalOrder.TUSCAN: Fraction(7, 1),
        ClassicalOrder.DORIC: Fraction(8, 1),
        ClassicalOrder.IONIC: Fraction(9, 1),
        ClassicalOrder.CORINTHIAN: Fraction(10, 1),
        ClassicalOrder.COMPOSITE: Fraction(10, 1),
    },
}


CLASSICAL_MOLDINGS: tuple[MoldingProfile, ...] = (
    MoldingProfile(
        name="Fillet (Listel)",
        latin_greek_root="regula / taenia",
        curve_type="rectilinear",
        projection_ratio=Fraction(1, 1),
        structural_role="Separating band and crisp shadow stop between curved profiles.",
        compass_rule="Orthogonal vertical rise and horizontal projection.",
    ),
    MoldingProfile(
        name="Torus",
        latin_greek_root="torus (cushion)",
        curve_type="convex_semicircle",
        projection_ratio=Fraction(1, 2),
        structural_role="Compressive base cushion binding shaft to plinth.",
        compass_rule="Semicircle centered at vertical midpoint with radius H/2.",
    ),
    MoldingProfile(
        name="Astragal",
        latin_greek_root="astragalos",
        curve_type="convex_semicircle",
        projection_ratio=Fraction(1, 2),
        structural_role="Necking ring terminating the shaft below the capital.",
        compass_rule="Small torus semicircle paired with a recessed fillet.",
    ),
    MoldingProfile(
        name="Scotia",
        latin_greek_root="skotia (darkness)",
        curve_type="concave_compound",
        projection_ratio=Fraction(2, 3),
        structural_role="Deep shadow channel separating upper and lower Attic base tori.",
        compass_rule="Two tangent circular arcs of radii H/3 (upper) and 2H/3 (lower).",
    ),
    MoldingProfile(
        name="Ovolo (Echinus)",
        latin_greek_root="echinos",
        curve_type="convex_quarter_round",
        projection_ratio=Fraction(1, 1),
        structural_role="Load-bearing bracket transition beneath abacus or cornice.",
        compass_rule="Quarter-circle arc (or 60-degree equilateral segment) projecting outward.",
    ),
    MoldingProfile(
        name="Cavetto",
        latin_greek_root="cavus (hollow)",
        curve_type="concave_quarter_round",
        projection_ratio=Fraction(1, 1),
        structural_role="Hollow crowning or receding cove profile.",
        compass_rule="Quarter-circle concave arc swept from top-outer corner.",
    ),
    MoldingProfile(
        name="Cyma Recta (Sima)",
        latin_greek_root="kyma (wave)",
        curve_type="double_inflection_concave_over_convex",
        projection_ratio=Fraction(1, 1),
        structural_role="Crowning gutter profile terminating a classical cornice against the sky.",
        compass_rule="Two tangent arcs of equal radius joined at the diagonal midpoint.",
    ),
    MoldingProfile(
        name="Cyma Reversa (Lesbian Cymatium)",
        latin_greek_root="kyma",
        curve_type="double_inflection_convex_over_concave",
        projection_ratio=Fraction(1, 1),
        structural_role="Supporting bed-molding transition carrying weight upward and outward.",
        compass_rule="Convex upper arc tangent to concave lower arc at diagonal midpoint.",
    ),
)


def compute_order_dimensions(
    order: ClassicalOrder,
    module_mm: Fraction = Fraction(300, 1),
) -> OrderDimensions:
    """Scale a Vignola order to exact physical millimeter dimensions for a given module.

    Args:
        order: Canonical classical order enum value.
        module_mm: Lower shaft radius ``M`` in millimeters (exact :class:`fractions.Fraction`).

    Returns:
        Exact :class:`OrderDimensions` scaled to ``module_mm``.
    """
    props = VIGNOLA_CANON[order]
    return OrderDimensions(
        order=order,
        module_mm=module_mm,
        pedestal_mm=props.pedestal_height * module_mm,
        base_mm=props.column_base * module_mm,
        shaft_mm=props.column_shaft * module_mm,
        capital_mm=props.column_capital * module_mm,
        architrave_mm=props.entablature_architrave * module_mm,
        frieze_mm=props.entablature_frieze * module_mm,
        cornice_mm=props.entablature_cornice * module_mm,
        lower_diameter_mm=Fraction(2, 1) * module_mm,
        upper_diameter_mm=Fraction(2, 1) * props.upper_shaft_radius * module_mm,
    )


def entasis_radius(
    order: ClassicalOrder,
    height_fraction: Fraction,
) -> Fraction:
    """Compute exact rational shaft radius at normalized height ``t`` in ``[0, 1]``.

    Follows Vignola's canonical rule: the lower third of the shaft (``t <= 1/3``) rises
    cylindrically at radius ``1M``; the upper two-thirds diminish smoothly along a
    parabolic rational law from ``1M`` at ``t = 1/3`` to ``upper_shaft_radius`` at ``t = 1``.

    Args:
        order: Canonical classical order enum value.
        height_fraction: Normalized elevation along the shaft, ``0 <= t <= 1``.

    Returns:
        Exact shaft radius in modules ``M``.

    Raises:
        ValueError: If ``height_fraction`` lies outside ``[0, 1]``.
    """
    if height_fraction < 0 or height_fraction > 1:
        raise ValueError(f"height_fraction must lie in [0, 1], got {height_fraction}")
    lower_third = Fraction(1, 3)
    if height_fraction <= lower_third:
        return Fraction(1, 1)
    props = VIGNOLA_CANON[order]
    u = (height_fraction - lower_third) / Fraction(2, 3)
    diminution = (Fraction(1, 1) - props.upper_shaft_radius) * (u * u)
    return Fraction(1, 1) - diminution


def export_order_spec(
    order: ClassicalOrder,
    module_mm: Fraction = Fraction(300, 1),
) -> dict[str, Any]:
    """Export a deterministic IngeTrazo / BIM parameter descriptor for a classical order.

    Args:
        order: Canonical classical order enum value.
        module_mm: Lower shaft radius in millimeters.

    Returns:
        JSON-serializable specification with exact rational strings and millimeter values.
    """
    props = VIGNOLA_CANON[order]
    dims = compute_order_dimensions(order, module_mm=module_mm)
    entasis_samples = [
        {
            "t": str(Fraction(step, 6)),
            "radius_modules": str(entasis_radius(order, Fraction(step, 6))),
        }
        for step in range(7)
    ]
    return {
        "canon": "Vignola (1562) Regola delli cinque ordini",
        "order": order.value,
        "ifc_class": "IfcColumn",
        "parts_per_module": props.parts_per_module,
        "module_mm": str(module_mm),
        "ratios_in_modules": {
            "pedestal": str(props.pedestal_height),
            "column": str(props.column_height),
            "entablature": str(props.entablature_height),
            "total": str(props.total_height),
            "column_diameters": str(props.column_diameters),
            "upper_shaft_radius": str(props.upper_shaft_radius),
        },
        "dimensions_mm": {
            "pedestal": float(dims.pedestal_mm),
            "base": float(dims.base_mm),
            "shaft": float(dims.shaft_mm),
            "capital": float(dims.capital_mm),
            "architrave": float(dims.architrave_mm),
            "frieze": float(dims.frieze_mm),
            "cornice": float(dims.cornice_mm),
            "total_height": float(dims.total_height_mm),
            "lower_diameter": float(dims.lower_diameter_mm),
            "upper_diameter": float(dims.upper_diameter_mm),
        },
        "entasis_samples": entasis_samples,
    }


def render_five_orders_svg(equal_module: bool = True) -> str:
    """Render a standalone dark/light theme-safe SVG elevation of Vignola's Five Orders.

    Args:
        equal_module: When ``True``, all five orders share equal lower shaft radius ``M``
            so height grows from Tuscan (22-1/6 M) to Corinthian/Composite (31-2/3 M).
            When ``False``, all five normalize to equal total height.

    Returns:
        XML-valid SVG document string.
    """
    width = 960
    height = 560
    baseline_y = 490.0
    max_draw_h = 370.0
    max_total_m = float(VIGNOLA_CANON[ClassicalOrder.CORINTHIAN].total_height)

    lines: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" '
        'aria-label="Vignola 1562 Five Classical Orders Proportional Elevation">',
        "  <style>",
        "    .svg-bg { fill: #f8f6f1; }",
        "    .ink { stroke: #1d2430; fill: none; stroke-width: 1.5; }",
        "    .pedestal { fill: #d9cfc1; stroke: #1d2430; stroke-width: 1.2; }",
        "    .shaft { fill: #e9e2d6; stroke: #1d2430; stroke-width: 1.4; }",
        "    .entab { fill: #cbbca6; stroke: #1d2430; stroke-width: 1.2; }",
        "    .datum { stroke: #b8860b; stroke-width: 0.9; stroke-dasharray: 4 4; }",
        "    .label { font-family: Georgia, serif; fill: #1d2430; font-size: 13px; }",
        "    .sub { font-family: monospace; fill: #4a5568; font-size: 11px; }",
        "    .title { font-family: Georgia, serif; fill: #1d2430; font-size: 18px; "
        "font-weight: bold; }",
        "    @media (prefers-color-scheme: dark) {",
        "      .svg-bg { fill: #12151c; }",
        "      .ink { stroke: #e5dec9; }",
        "      .pedestal { fill: #2a2f3d; stroke: #e5dec9; }",
        "      .shaft { fill: #1f2430; stroke: #e5dec9; }",
        "      .entab { fill: #353028; stroke: #e5dec9; }",
        "      .datum { stroke: #e0a82e; }",
        "      .label, .title { fill: #f0eadc; }",
        "      .sub { fill: #a7b3c6; }",
        "    }",
        "  </style>",
        f'  <rect class="svg-bg" x="0" y="0" width="{width}" height="{height}"/>',
        '  <text class="title" x="480" y="34" text-anchor="middle">'
        "Vignola (1562) — Parametric Elevation of the Five Classical Orders</text>",
        '  <text class="sub" x="480" y="54" text-anchor="middle">'
        + (
            "Equal Module M (Pedestal = 1/3 Column · Entablature = 1/4 Column · Exact Rational)"
            if equal_module
            else "Normalized Equal Total Height (Comparing Relative Module &amp; Slenderness)"
        )
        + "</text>",
        f'  <line class="ink" x1="48" y1="{baseline_y:.1f}" x2="912" y2="{baseline_y:.1f}"/>',
    ]

    orders = list(ClassicalOrder)
    spacing = 172.0
    start_x = 136.0
    for idx, order in enumerate(orders):
        props = VIGNOLA_CANON[order]
        cx = start_x + idx * spacing
        total_m = float(props.total_height)
        scale = (max_draw_h / max_total_m) if equal_module else (max_draw_h / total_m)

        ped_h = float(props.pedestal_height) * scale
        base_h = float(props.column_base) * scale
        shaft_h = float(props.column_shaft) * scale
        cap_h = float(props.column_capital) * scale
        arch_h = float(props.entablature_architrave) * scale
        frieze_h = float(props.entablature_frieze) * scale
        corn_h = float(props.entablature_cornice) * scale

        r_bot = 1.0 * scale * 1.45
        r_top = float(props.upper_shaft_radius) * scale * 1.45
        ped_half = r_bot * 1.42
        base_half = r_bot * 1.32
        cap_half = r_bot * 1.38
        ent_half = r_bot * 1.55
        corn_half = r_bot * 1.88

        y = baseline_y
        y_ped_top = y - ped_h
        y_base_top = y_ped_top - base_h
        y_shaft_top = y_base_top - shaft_h
        y_cap_top = y_shaft_top - cap_h
        y_arch_top = y_cap_top - arch_h
        y_frieze_top = y_arch_top - frieze_h
        y_corn_top = y_frieze_top - corn_h

        # Shaft polygon with Vignola lower-third cylindrical rise + upper-two-thirds taper
        y_third = y_base_top - (shaft_h / 3.0)
        shaft_pts = (
            f"{cx - r_bot:.1f},{y_base_top:.1f} "
            f"{cx - r_bot:.1f},{y_third:.1f} "
            f"{cx - r_top:.1f},{y_shaft_top:.1f} "
            f"{cx + r_top:.1f},{y_shaft_top:.1f} "
            f"{cx + r_bot:.1f},{y_third:.1f} "
            f"{cx + r_bot:.1f},{y_base_top:.1f}"
        )

        lines.append(f'  <g id="order-{order.value}">')
        # Pedestal
        lines.append(
            f'    <rect class="pedestal" x="{cx - ped_half:.1f}" y="{y_ped_top:.1f}" '
            f'width="{2 * ped_half:.1f}" height="{ped_h:.1f}"/>'
        )
        # Column base
        lines.append(
            f'    <rect class="pedestal" x="{cx - base_half:.1f}" y="{y_base_top:.1f}" '
            f'width="{2 * base_half:.1f}" height="{base_h:.1f}"/>'
        )
        # Shaft
        lines.append(f'    <polygon class="shaft" points="{shaft_pts}"/>')
        # Capital
        lines.append(
            f'    <polygon class="pedestal" points="'
            f"{cx - r_top:.1f},{y_shaft_top:.1f} "
            f"{cx - cap_half:.1f},{y_cap_top:.1f} "
            f"{cx + cap_half:.1f},{y_cap_top:.1f} "
            f'{cx + r_top:.1f},{y_shaft_top:.1f}"/>'
        )
        # Entablature: Architrave, Frieze, Cornice
        lines.append(
            f'    <rect class="entab" x="{cx - ent_half:.1f}" y="{y_arch_top:.1f}" '
            f'width="{2 * ent_half:.1f}" height="{arch_h:.1f}"/>'
        )
        lines.append(
            f'    <rect class="shaft" x="{cx - ent_half:.1f}" y="{y_frieze_top:.1f}" '
            f'width="{2 * ent_half:.1f}" height="{frieze_h:.1f}"/>'
        )
        lines.append(
            f'    <polygon class="entab" points="'
            f"{cx - ent_half:.1f},{y_frieze_top:.1f} "
            f"{cx - corn_half:.1f},{y_corn_top:.1f} "
            f"{cx + corn_half:.1f},{y_corn_top:.1f} "
            f'{cx + ent_half:.1f},{y_frieze_top:.1f}"/>'
        )
        # Axis & crown datum
        lines.append(
            f'    <line class="datum" x1="{cx:.1f}" y1="{y_corn_top - 10:.1f}" '
            f'x2="{cx:.1f}" y2="{baseline_y + 4:.1f}"/>'
        )
        # Labels
        name_text = escape(order.value.title())
        ratio_text = escape(f"{props.column_height}M ({props.column_diameters}D)")
        total_text = escape(f"Total {props.total_height}M")
        lines.append(
            f'    <text class="label" x="{cx:.1f}" y="514" text-anchor="middle">'
            f"{name_text}</text>"
        )
        lines.append(
            f'    <text class="sub" x="{cx:.1f}" y="531" text-anchor="middle">'
            f"{ratio_text}</text>"
        )
        lines.append(
            f'    <text class="sub" x="{cx:.1f}" y="546" text-anchor="middle">'
            f"{total_text}</text>"
        )
        lines.append("  </g>")

    lines.append("</svg>")
    return "\n".join(lines) + "\n"
