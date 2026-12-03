"""Classic architectural orders, drawing treatises, and exact parametric systems."""

from __future__ import annotations

from .catalog import (
    DEFAULT_SHELF_PATH,
    DrawingPlateSpec,
    ImprintMeta,
    OrderWork,
    PillarSpec,
    ShelfCatalog,
    load_shelf,
)
from .crosswalk import BUILDING_CROSSWALK, ClassificationMapping, lookup_by_ifc, lookup_by_organ
from .harvester import MirrorRecord, harvest_work, load_provenance, plan_harvest
from .parametric import (
    CLASSICAL_MOLDINGS,
    MASTER_HEIGHT_MATRIX,
    VIGNOLA_CANON,
    ClassicalOrder,
    MoldingProfile,
    OrderDimensions,
    OrderProportions,
    compute_order_dimensions,
    entasis_radius,
    export_order_spec,
    render_five_orders_svg,
)

__version__ = "0.1.0"

__all__ = [
    "BUILDING_CROSSWALK",
    "CLASSICAL_MOLDINGS",
    "DEFAULT_SHELF_PATH",
    "MASTER_HEIGHT_MATRIX",
    "VIGNOLA_CANON",
    "ClassicalOrder",
    "ClassificationMapping",
    "DrawingPlateSpec",
    "ImprintMeta",
    "MirrorRecord",
    "MoldingProfile",
    "OrderDimensions",
    "OrderProportions",
    "OrderWork",
    "PillarSpec",
    "ShelfCatalog",
    "__version__",
    "compute_order_dimensions",
    "entasis_radius",
    "export_order_spec",
    "harvest_work",
    "load_provenance",
    "load_shelf",
    "lookup_by_ifc",
    "lookup_by_organ",
    "plan_harvest",
    "render_five_orders_svg",
]
