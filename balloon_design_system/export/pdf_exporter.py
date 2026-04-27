"""PDF recipe exporter."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas

from core.colors import color_map
from core.models import ColorDefinition, DesignProject, SizeDefinition
from core.sizes import size_map

PAGE_MARGIN = 0.75 * inch
TEXT_DARK = colors.HexColor("#1F2933")
TEXT_MUTED = colors.HexColor("#52616B")
LINE = colors.HexColor("#D9E2EC")
PANEL = colors.HexColor("#F7F9FB")


def export_recipe_pdf(project: DesignProject, image_paths: dict[str, Path], output_path: Path) -> Path:
    """Create a simple printable PDF recipe."""

    output_path.parent.mkdir(parents=True, exist_ok=True)
    pdf = canvas.Canvas(str(output_path), pagesize=letter)
    pdf.setTitle(f"{project.design_name} Recipe")
    _draw_cover_page(pdf, project, image_paths["preview_png"])
    _draw_recipe_page(pdf, image_paths)
    _draw_counts_page(pdf, project)
    pdf.save()
    return output_path


def _draw_cover_page(pdf: canvas.Canvas, project: DesignProject, preview_path: Path) -> None:
    """Draw the cover page with the full design mockup."""

    page_width, page_height = letter
    _draw_page_header(pdf, project.design_name, project.technique.name)
    pdf.setStrokeColor(LINE)
    pdf.setFillColor(PANEL)
    pdf.roundRect(page_width - 2.25 * inch, page_height - 1.15 * inch, 1.5 * inch, 0.5 * inch, 8, fill=1, stroke=1)
    pdf.setFillColor(TEXT_MUTED)
    pdf.setFont("Helvetica", 8)
    pdf.drawCentredString(page_width - 1.5 * inch, page_height - 0.87 * inch, "LOGO / BRAND")

    _draw_summary_cards(
        pdf,
        [
            ("Design ID", project.design_id),
            ("Estimated Size", f"{project.physical_dimensions.width_feet} ft W x {project.physical_dimensions.height_feet} ft H"),
            ("Total Balloons", str(project.counts.total_balloons)),
        ],
        y=page_height - 1.62 * inch,
    )
    _draw_image(pdf, preview_path, PAGE_MARGIN, 1.05 * inch, page_width - 1.5 * inch, 5.75 * inch)
    pdf.setFont("Helvetica-Oblique", 9)
    pdf.setFillColor(TEXT_MUTED)
    pdf.drawCentredString(page_width / 2, 0.65 * inch, "Generated preview for balloon recipe planning")
    pdf.showPage()


def _draw_recipe_page(pdf: canvas.Canvas, image_paths: dict[str, Path]) -> None:
    """Draw ribbon and color-code recipe images."""

    page_width, page_height = letter
    _draw_page_header(pdf, "Recipe Layout", "Ribbon breakdown and color-coded recipe")
    _draw_section_label(pdf, "Ribbon / Column Breakdown", PAGE_MARGIN, page_height - 1.18 * inch)
    _draw_image(pdf, image_paths["ribbon_png"], PAGE_MARGIN, 4.12 * inch, page_width - 1.5 * inch, 2.95 * inch)
    _draw_section_label(pdf, "Color-Coded View", PAGE_MARGIN, 3.75 * inch)
    _draw_image(pdf, image_paths["color_code_png"], PAGE_MARGIN, 0.55 * inch, page_width - 1.5 * inch, 2.95 * inch)
    pdf.showPage()


def _draw_counts_page(pdf: canvas.Canvas, project: DesignProject) -> None:
    """Draw summary tables for materials and dimensions."""

    _, page_height = letter
    colors_by_id = color_map(project.palette)
    sizes_by_id = size_map(project.sizes)
    _draw_page_header(pdf, "Material Summary", project.technique.name)
    _draw_summary_cards(
        pdf,
        [
            ("Visible Units", str(project.counts.total_visible_units)),
            ("Total Balloons", str(project.counts.total_balloons)),
            ("Est. Size", f"{project.physical_dimensions.width_feet} ft W x {project.physical_dimensions.height_feet} ft H"),
        ],
        y=page_height - 1.35 * inch,
    )
    y = page_height - 2.05 * inch
    left_x = PAGE_MARGIN
    right_x = 3.95 * inch
    y_left = _draw_count_table(
        pdf,
        "Actual Balloons by Color",
        [(f"{key} - {colors_by_id[key].name}", value) for key, value in project.counts.by_color.items()],
        left_x,
        y,
    )
    y_left = _draw_count_table(
        pdf,
        "Visible Units by Color",
        [(f"{key} - {colors_by_id[key].name}", value) for key, value in project.counts.visible_by_color.items()],
        left_x,
        y_left - 0.18 * inch,
    )
    y_right = _draw_count_table(
        pdf,
        "Counts by Size",
        [(f"{key} - {sizes_by_id[key].label}", value) for key, value in project.counts.by_size.items()],
        right_x,
        y,
    )
    y_right = _draw_count_table(
        pdf,
        "Counts by Type",
        list(project.counts.by_type.items()),
        right_x,
        y_right - 0.18 * inch,
    )
    y = min(y_left, y_right) - 0.2 * inch
    y = _draw_compound_count_section(
        pdf,
        "Counts by Color + Size",
        project.counts.by_color_and_size,
        y,
        lambda key: _format_color_size_key(key, colors_by_id, sizes_by_id),
        columns=2,
    )
    _draw_compound_count_section(
        pdf,
        "Counts by Color + Type + Size",
        project.counts.by_color_type_size,
        y - 0.18 * inch,
        lambda key: _format_color_type_size_key(key, colors_by_id, sizes_by_id),
        columns=2,
    )


def _draw_image(pdf: canvas.Canvas, image_path: Path, x: float, y: float, max_width: float, max_height: float) -> None:
    """Draw an image while preserving aspect ratio."""

    pdf.drawImage(str(image_path), x, y, width=max_width, height=max_height, preserveAspectRatio=True, anchor="c")


def _draw_page_header(pdf: canvas.Canvas, title: str, subtitle: str) -> None:
    """Draw a consistent PDF page header."""

    _, page_height = letter
    pdf.setFillColor(TEXT_DARK)
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(PAGE_MARGIN, page_height - 0.62 * inch, title)
    pdf.setFillColor(TEXT_MUTED)
    pdf.setFont("Helvetica", 10)
    pdf.drawString(PAGE_MARGIN, page_height - 0.86 * inch, subtitle)
    pdf.setStrokeColor(LINE)
    pdf.line(PAGE_MARGIN, page_height - 1.02 * inch, letter[0] - PAGE_MARGIN, page_height - 1.02 * inch)


def _draw_section_label(pdf: canvas.Canvas, label: str, x: float, y: float) -> None:
    """Draw a small section label."""

    pdf.setFillColor(TEXT_DARK)
    pdf.setFont("Helvetica-Bold", 11)
    pdf.drawString(x, y, label)


def _draw_summary_cards(pdf: canvas.Canvas, cards: list[tuple[str, str]], y: float) -> None:
    """Draw compact summary cards."""

    card_width = 1.65 * inch
    card_height = 0.43 * inch
    gap = 0.15 * inch
    for index, (label, value) in enumerate(cards):
        x = PAGE_MARGIN + index * (card_width + gap)
        pdf.setFillColor(PANEL)
        pdf.setStrokeColor(LINE)
        pdf.roundRect(x, y, card_width, card_height, 6, fill=1, stroke=1)
        pdf.setFillColor(TEXT_MUTED)
        pdf.setFont("Helvetica", 7)
        pdf.drawString(x + 0.08 * inch, y + 0.26 * inch, label.upper())
        pdf.setFillColor(TEXT_DARK)
        pdf.setFont("Helvetica-Bold", 8)
        pdf.drawString(x + 0.08 * inch, y + 0.1 * inch, _truncate(value, 28))


def _draw_count_table(pdf: canvas.Canvas, title: str, rows: list[tuple[str, int]], x: float, y: float) -> float:
    """Draw a compact two-column count table."""

    table_width = 2.8 * inch
    row_height = 0.2 * inch
    pdf.setFillColor(TEXT_DARK)
    pdf.setFont("Helvetica-Bold", 10)
    pdf.drawString(x, y, title)
    y -= 0.12 * inch
    pdf.setStrokeColor(LINE)
    pdf.line(x, y, x + table_width, y)
    y -= 0.18 * inch
    pdf.setFont("Helvetica", 8)
    for label, count in rows:
        pdf.setFillColor(TEXT_DARK)
        pdf.drawString(x, y, _truncate(label, 27))
        pdf.drawRightString(x + table_width, y, str(count))
        y -= row_height
    return y


def _draw_compound_count_section(
    pdf: canvas.Canvas,
    title: str,
    counts: dict[str, int],
    y: float,
    formatter: Callable[[str], str],
    columns: int = 1,
) -> float:
    """Draw a compact key/value count section."""

    if y < 1.1 * inch:
        pdf.showPage()
        _draw_page_header(pdf, title, "continued")
        y = letter[1] - 1.25 * inch
    pdf.setFont("Helvetica-Bold", 11)
    pdf.drawString(PAGE_MARGIN, y, title)
    y -= 0.25 * inch
    pdf.setFont("Helvetica", 9)
    column_width = (letter[0] - 2 * PAGE_MARGIN) / columns
    column_index = 0
    start_y = y
    for index, (key, count) in enumerate(counts.items()):
        if y < 0.75 * inch and column_index < columns - 1:
            column_index += 1
            y = start_y
        elif y < 0.75 * inch:
            pdf.showPage()
            _draw_page_header(pdf, title, "continued")
            y = letter[1] - 1.25 * inch
            column_index = 0
            start_y = y
            pdf.setFont("Helvetica", 9)
        x = PAGE_MARGIN + column_index * column_width
        pdf.drawString(x, y, f"{_truncate(formatter(key), 36)}: {count}")
        y -= 0.19 * inch
    return y


def _format_color_size_key(
    key: str,
    colors_by_id: dict[str, ColorDefinition],
    sizes_by_id: dict[str, SizeDefinition],
) -> str:
    """Format a color|size count key for human-readable PDF output."""

    color_id, size_id = key.split("|")
    color_name = colors_by_id[color_id].name
    size_label = sizes_by_id[size_id].label
    return f"{color_id} {color_name} / {size_label}"


def _format_color_type_size_key(
    key: str,
    colors_by_id: dict[str, ColorDefinition],
    sizes_by_id: dict[str, SizeDefinition],
) -> str:
    """Format a color|type|size count key for human-readable PDF output."""

    color_id, unit_type, size_id = key.split("|")
    color_name = colors_by_id[color_id].name
    size_label = sizes_by_id[size_id].label
    return f"{color_id} {color_name} / {unit_type} / {size_label}"


def _truncate(value: str, max_length: int) -> str:
    """Truncate long table values for compact PDF cells."""

    if len(value) <= max_length:
        return value
    return f"{value[: max_length - 1]}..."
