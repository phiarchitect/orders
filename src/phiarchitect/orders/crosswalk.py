"""Crosswalk mapping architectural elements across classification orders and anchors."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

__all__ = [
    "BUILDING_CROSSWALK",
    "ClassificationMapping",
    "lookup_by_ifc",
    "lookup_by_organ",
]


@dataclass(frozen=True, slots=True)
class ClassificationMapping:
    """Alignment of an architectural domain across elemental, trade, faceted, and library orders."""

    element_name: str
    uniformat: str
    masterformat: str
    ci_sfb: str
    omniclass_table_21: str
    ifc_class: str
    brand_6s_layer: str
    fabrica_trade: str
    holonica_organ: str
    lcc_call_class: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize this crosswalk record to a dictionary.

        Returns:
            Dictionary representation of all aligned classification fields.
        """
        return asdict(self)


BUILDING_CROSSWALK: tuple[ClassificationMapping, ...] = (
    ClassificationMapping(
        element_name="Substructure & Foundation",
        uniformat="A10 Foundations",
        masterformat="03 30 00 Cast-in-Place Concrete",
        ci_sfb="(16) Retaining / Foundation Elements",
        omniclass_table_21="21-01 10 Foundations",
        ifc_class="IfcFooting",
        brand_6s_layer="Site / Structure",
        fabrica_trade="concrete",
        holonica_organ="skeleton",
        lcc_call_class="TH2101",
    ),
    ClassificationMapping(
        element_name="Primary Structural Frame & Columns",
        uniformat="B10 Superstructure",
        masterformat="05 10 00 Structural Metal / 06 10 00 Rough Carpentry",
        ci_sfb="(28) Structural Frame Elements",
        omniclass_table_21="21-02 10 Superstructure",
        ifc_class="IfcColumn",
        brand_6s_layer="Structure",
        fabrica_trade="wood-and-plastics",
        holonica_organ="skeleton",
        lcc_call_class="NA2810 / TH2252",
    ),
    ClassificationMapping(
        element_name="Exterior Enclosure & Thermal Skin",
        uniformat="B20 Exterior Vertical Enclosures",
        masterformat="07 20 00 Thermal Protection",
        ci_sfb="(21) External Walls",
        omniclass_table_21="21-02 20 Exterior Vertical Enclosures",
        ifc_class="IfcWall",
        brand_6s_layer="Skin",
        fabrica_trade="thermal-and-moisture",
        holonica_organ="skin",
        lcc_call_class="TH2201",
    ),
    ClassificationMapping(
        element_name="Roofing & Daylighting Skylights",
        uniformat="B30 Exterior Horizontal Enclosures",
        masterformat="07 50 00 Membrane Roofing / 08 60 00 Roof Windows",
        ci_sfb="(27) Roofs",
        omniclass_table_21="21-02 30 Exterior Horizontal Enclosures",
        ifc_class="IfcRoof",
        brand_6s_layer="Skin",
        fabrica_trade="openings",
        holonica_organ="skin",
        lcc_call_class="NA2900 / TH2391",
    ),
    ClassificationMapping(
        element_name="Interior Space Partitions & Reading Rooms",
        uniformat="C10 Interior Construction",
        masterformat="09 20 00 Plaster & Gypsum / 06 40 00 Architectural Woodwork",
        ci_sfb="(22) Internal Walls",
        omniclass_table_21="21-03 10 Interior Construction",
        ifc_class="IfcSpace",
        brand_6s_layer="Space Plan",
        fabrica_trade="finishes",
        holonica_organ="cavities",
        lcc_call_class="NA2850 / Z679",
    ),
    ClassificationMapping(
        element_name="Plumbing & Gravity Drainage Vessels",
        uniformat="D20 Plumbing",
        masterformat="22 10 00 Plumbing Piping",
        ci_sfb="(52) Drainage / (53) Water Supply",
        omniclass_table_21="21-04 20 Plumbing",
        ifc_class="IfcPipeSegment",
        brand_6s_layer="Services",
        fabrica_trade="plumbing",
        holonica_organ="vessels",
        lcc_call_class="TH6101",
    ),
    ClassificationMapping(
        element_name="Ventilation, Tempering & HVAC Lungs",
        uniformat="D30 HVAC",
        masterformat="23 30 00 HVAC Air Distribution",
        ci_sfb="(57) Ventilation & Air Conditioning",
        omniclass_table_21="21-04 30 Heating, Ventilation & Air Conditioning",
        ifc_class="IfcDuctSegment",
        brand_6s_layer="Services",
        fabrica_trade="mechanical-hvac",
        holonica_organ="lungs",
        lcc_call_class="TH7005",
    ),
    ClassificationMapping(
        element_name="Electrical Power & Energy Metabolism",
        uniformat="D50 Electrical",
        masterformat="26 20 00 Low-Voltage Distribution",
        ci_sfb="(63) Lighting & Power Installations",
        omniclass_table_21="21-04 50 Electrical",
        ifc_class="IfcCableSegment",
        brand_6s_layer="Services",
        fabrica_trade="electrical",
        holonica_organ="metabolism",
        lcc_call_class="TK4001",
    ),
    ClassificationMapping(
        element_name="Sensing, Telemetry & Building Controls",
        uniformat="D60 Electronic Safety & Security / Controls",
        masterformat="25 00 00 Integrated Automation",
        ci_sfb="(68) Security & Control Installations",
        omniclass_table_21="21-04 60 Communications & Controls",
        ifc_class="IfcSensor",
        brand_6s_layer="Services",
        fabrica_trade="electrical",
        holonica_organ="nervous",
        lcc_call_class="TJ213",
    ),
)


def lookup_by_ifc(ifc_class: str) -> list[ClassificationMapping]:
    """Return crosswalk entries matching a canonical buildingSMART IFC entity class.

    Args:
        ifc_class: Exact IFC entity name such as ``"IfcColumn"`` or ``"IfcWall"``.

    Returns:
        List of matching :class:`ClassificationMapping` rows.
    """
    return [row for row in BUILDING_CROSSWALK if row.ifc_class == ifc_class]


def lookup_by_organ(organ_key: str) -> list[ClassificationMapping]:
    """Return crosswalk entries aligned with a ``phiarchitect/holonica`` organ system.

    Args:
        organ_key: Organ identifier (e.g. ``"skeleton"``, ``"skin"``, ``"lungs"``).

    Returns:
        List of matching :class:`ClassificationMapping` rows.
    """
    return [row for row in BUILDING_CROSSWALK if row.holonica_organ == organ_key]
