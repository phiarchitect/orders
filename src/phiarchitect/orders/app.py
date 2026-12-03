"""CLI entrypoint for querying phiarchitect/orders shelf, crosswalks, and parametric models."""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path

from .catalog import load_shelf
from .crosswalk import BUILDING_CROSSWALK
from .harvester import plan_harvest
from .parametric import (
    VIGNOLA_CANON,
    ClassicalOrder,
    export_order_spec,
    render_five_orders_svg,
)

__all__ = ["build_parser", "run"]


def build_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the ``phiarchitect-orders`` CLI.

    Returns:
        Configured :class:`argparse.ArgumentParser`.
    """
    parser = argparse.ArgumentParser(
        prog="phiarchitect-orders",
        description=(
            "Architectural Orders shelf, building crosswalks, and parametric Vignola engine."
        ),
    )
    sub = parser.add_subparsers(dest="command", required=False)

    p_sum = sub.add_parser("summary", help="Show shelf coverage metrics.")
    p_sum.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_shelf = sub.add_parser("shelf", help="List cataloged architectural order treatises.")
    p_shelf.add_argument("--pillar", default=None, help="Filter by pillar key.")
    p_shelf.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_plates = sub.add_parser("plates", help="List targeted drawing plates across the shelf.")
    p_plates.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_plan = sub.add_parser("harvest-plan", help="Show rights-cleared public-domain harvest plan.")
    p_plan.add_argument("--slug", default=None, help="Filter by work slug.")
    p_plan.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_order = sub.add_parser("order", help="Export exact Vignola modular parameters for an order.")
    p_order.add_argument(
        "name",
        choices=[item.value for item in ClassicalOrder],
        help="Classical order name.",
    )
    p_order.add_argument(
        "--module-mm",
        default="300",
        help="Lower shaft radius M in millimeters (rational string, e.g. 300 or 250/1).",
    )
    p_order.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_svg = sub.add_parser("render-svg", help="Render the Five Classical Orders elevation SVG.")
    p_svg.add_argument("--out", type=Path, required=True, help="Output SVG file path.")
    p_svg.add_argument(
        "--equal-height",
        action="store_true",
        help="Normalize all five orders to equal total height instead of equal module M.",
    )

    p_cw = sub.add_parser("crosswalk", help="Show building classification crosswalk.")
    p_cw.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    return parser


def run(argv: list[str] | None = None) -> int:
    """Execute the ``phiarchitect-orders`` CLI command.

    Args:
        argv: Optional command-line arguments list.

    Returns:
        POSIX exit status code (``0`` on success).
    """
    parser = build_parser()
    args = parser.parse_args(argv)
    command = args.command or "summary"
    shelf = load_shelf()

    if command == "summary":
        payload = shelf.summary()
        if getattr(args, "as_json", False):
            print(json.dumps(payload, indent=2))
        else:
            print(f"{shelf.imprint.title} ({shelf.imprint.org}/{shelf.imprint.repo})")
            print(
                f"Works: {payload['work_count']} | Plates: {payload['plate_count']} | "
                f"Harvestable: {payload['harvestable_count']}"
            )
            for key, count in payload["pillar_counts"].items():
                print(f"  - {key}: {count}")
        return 0

    if command == "shelf":
        works = shelf.by_pillar(args.pillar) if args.pillar else shelf.works
        if args.as_json:
            print(json.dumps([w.to_dict() for w in works], indent=2))
        else:
            for work in works:
                print(f"[{work.stage}] {work.slug} ({work.year}) — {work.title} [{work.author}]")
        return 0

    if command == "plates":
        pairs = shelf.all_plates()
        if args.as_json:
            print(
                json.dumps(
                    [
                        {
                            "work_slug": work.slug,
                            "plate_id": plate.plate_id,
                            "title": plate.title,
                            "capture_mode": plate.capture_mode,
                        }
                        for work, plate in pairs
                    ],
                    indent=2,
                )
            )
        else:
            for work, plate in pairs:
                print(f"{plate.plate_id} ({plate.capture_mode}) [{work.slug}] — {plate.title}")
        return 0

    if command == "harvest-plan":
        plan = plan_harvest(slug=args.slug)
        if args.as_json:
            print(json.dumps(plan, indent=2))
        else:
            for item in plan:
                print(f"{item['slug']} ({item['rights_status']}): {len(item['urls'])} archive URLs")
        return 0

    if command == "order":
        order = ClassicalOrder(args.name)
        spec = export_order_spec(order, module_mm=Fraction(args.module_mm))
        if args.as_json:
            print(json.dumps(spec, indent=2))
        else:
            props = VIGNOLA_CANON[order]
            print(f"Vignola {order.value.title()} Order (M = {args.module_mm} mm)")
            print(
                f"  Pedestal: {props.pedestal_height}M | Column: {props.column_height}M "
                f"({props.column_diameters}D) | Entablature: {props.entablature_height}M"
            )
            total_mm = spec["dimensions_mm"]["total_height"]
            print(f"  Total height: {props.total_height}M = {total_mm} mm")
        return 0

    if command == "render-svg":
        svg_text = render_five_orders_svg(equal_module=not args.equal_height)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(svg_text, encoding="utf-8")
        print(f"Wrote {args.out}")
        return 0

    if command == "crosswalk":
        if args.as_json:
            print(json.dumps([row.to_dict() for row in BUILDING_CROSSWALK], indent=2))
        else:
            for row in BUILDING_CROSSWALK:
                print(
                    f"{row.element_name}: {row.uniformat} | {row.ifc_class} | "
                    f"Holonica={row.holonica_organ} | LCC={row.lcc_call_class}"
                )
        return 0

    return 1
