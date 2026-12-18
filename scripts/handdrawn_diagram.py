"""
handdrawn_diagram.py

Generates hand drawn style figures for FUTIA PDFs using matplotlib's
built in xkcd mode. Use this for anything that represents a real
physical thing or a conceptual sketch: a free body diagram, an
apparatus sketch, a circuit, a labeled schematic, a vector diagram, a
shaded region under a curve. It is not meant for precise data plots
such as a drag polar or a measured stress strain curve pulled
straight from a dataset. Those stay as clean rendered charts so the
numbers read correctly; save the sketch style for conceptual or
illustrative figures where a lecture note hand sketch look fits
better than a computer rendered one.

Color rule: never use matplotlib's default primary palette (its
default blue, red, green read as an obvious AI or stock-chart
signature). Every function below defaults to MUTED_PALETTE instead,
a small set of deep, desaturated tones. Pass a different name from
that dict, or a hex string, if a figure needs more than one color,
but stay inside the same family rather than reaching for a bright
primary.

Output: PNG at 300 dpi with a transparent background, sized to drop
straight into LaTeX with includegraphics. Each function returns the
saved file path.

Usage pattern for a new question:
    from handdrawn_diagram import free_body_diagram
    free_body_diagram(
        forces=[(0, 0, 1, 1, "N"), (0, 0, -1, -0.6, "W"), (0, 0, 1.2, -0.2, "F_friction")],
        out_path="figures/q3_fbd.png",
    )
Then in the .tex file:
    \\includegraphics[width=0.55\\textwidth]{figures/q3_fbd.png}
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch
import numpy as np
import os

# Deep, desaturated tones only. Pick from here before ever reaching
# for a bright primary red, blue, or green.
MUTED_PALETTE = {
    "maroon": "#6B2737",
    "bottle_green": "#2F4538",
    "slate": "#3C5A6E",
    "burgundy": "#5C1A28",
    "olive": "#6B6B3A",
    "deep_teal": "#1F4747",
    "rust": "#A5502D",
    "charcoal": "#2B2B2B",
}


def _color(name_or_hex):
    """Accepts a MUTED_PALETTE key or a raw hex string."""
    if name_or_hex in MUTED_PALETTE:
        return MUTED_PALETTE[name_or_hex]
    return name_or_hex


def _save(fig, out_path, dpi=300):
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    fig.savefig(out_path, dpi=dpi, transparent=True, bbox_inches="tight")
    plt.close(fig)
    return out_path


def free_body_diagram(forces, body_label="Body", out_path="figure.png",
                       figsize=(4, 4), color="charcoal"):
    """
    forces: list of (x0, y0, dx, dy, label) arrows pointing away from
    the body center. Keep dx, dy in a roughly -1.5 to 1.5 range, the
    plot is auto scaled around that.
    """
    c = _color(color)
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=figsize)
        body = mpatches.Rectangle((-0.35, -0.25), 0.7, 0.5,
                                   fill=False, linewidth=2, edgecolor=c)
        ax.add_patch(body)
        ax.text(0, 0, body_label, ha="center", va="center", fontsize=11,
                color=c)

        for (x0, y0, dx, dy, label) in forces:
            arrow = FancyArrowPatch((x0, y0), (x0 + dx, y0 + dy),
                                     arrowstyle="-|>", mutation_scale=18,
                                     linewidth=2, color=c)
            ax.add_patch(arrow)
            lx, ly = x0 + dx * 1.15, y0 + dy * 1.15
            ax.text(lx, ly, label, fontsize=12, ha="center", va="center",
                    color=c)

        lim = 1.8
        ax.set_xlim(-lim, lim)
        ax.set_ylim(-lim, lim)
        ax.set_aspect("equal")
        ax.axis("off")
        return _save(fig, out_path)


def labeled_schematic(boxes, arrows=None, out_path="figure.png", figsize=(6, 3),
                       color="charcoal"):
    """
    boxes: list of (x, y, w, h, label) rectangles.
    arrows: optional list of (x0, y0, x1, y1) connecting two box edges.
    Good for a simple process flow, a block diagram, a stage layout,
    anything that is boxes and labeled connections rather than a
    precise technical drawing.
    """
    c = _color(color)
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=figsize)
        for (x, y, w, h, label) in boxes:
            rect = mpatches.Rectangle((x, y), w, h, fill=False, linewidth=2,
                                       edgecolor=c)
            ax.add_patch(rect)
            ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
                     fontsize=10, color=c)
        if arrows:
            for (x0, y0, x1, y1) in arrows:
                arrow = FancyArrowPatch((x0, y0), (x1, y1),
                                         arrowstyle="-|>", mutation_scale=16,
                                         linewidth=2, color=c)
                ax.add_patch(arrow)
        all_x = [b[0] for b in boxes] + [b[0] + b[2] for b in boxes]
        all_y = [b[1] for b in boxes] + [b[1] + b[3] for b in boxes]
        pad = 0.4
        ax.set_xlim(min(all_x) - pad, max(all_x) + pad)
        ax.set_ylim(min(all_y) - pad, max(all_y) + pad)
        ax.set_aspect("equal")
        ax.axis("off")
        return _save(fig, out_path)


def sketch_curve(x, y, title="", xlabel="", ylabel="", out_path="figure.png",
                  figsize=(4.5, 3.2), color="slate"):
    """
    A conceptual, illustrative curve (e.g. qualitative trend sketch
    used in a theory note), not a data accurate plot. Pass clean
    arrays, the xkcd wobble is applied automatically.
    """
    c = _color(color)
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=figsize)
        ax.plot(x, y, linewidth=2.2, color=c)
        ax.set_title(title, fontsize=12, color=c)
        ax.set_xlabel(xlabel, fontsize=10)
        ax.set_ylabel(ylabel, fontsize=10)
        return _save(fig, out_path)


def annotated_axes_region(x, y, shade_from=None, shade_to=None, title="",
                           xlabel="", ylabel="", out_path="figure.png",
                           figsize=(4.5, 3.2), color="bottle_green"):
    """
    A curve with a shaded region under it between shade_from and
    shade_to, sketch style. Use for a concept illustration of area
    under a curve, work done, or a probability region, not for a
    dataset where the exact shaded area needs to be read precisely.
    """
    c = _color(color)
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=figsize)
        ax.plot(x, y, linewidth=2.2, color=c)
        if shade_from is not None and shade_to is not None:
            mask = (np.asarray(x) >= shade_from) & (np.asarray(x) <= shade_to)
            ax.fill_between(np.asarray(x)[mask], np.asarray(y)[mask],
                             color=c, alpha=0.25)
        ax.set_title(title, fontsize=12, color=c)
        ax.set_xlabel(xlabel, fontsize=10)
        ax.set_ylabel(ylabel, fontsize=10)
        return _save(fig, out_path)


def vector_diagram(vectors, out_path="figure.png", figsize=(4, 4),
                    color="maroon", origin_label="O"):
    """
    vectors: list of (dx, dy, label) arrows from a common origin.
    Use for resultant force or velocity sketches, Argand diagram style
    illustrations, or any multi-vector concept figure.
    """
    c = _color(color)
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=figsize)
        ax.plot(0, 0, marker="o", color=c, markersize=5)
        ax.text(-0.15, -0.2, origin_label, fontsize=11, color=c)
        max_extent = 1.0
        for (dx, dy, label) in vectors:
            arrow = FancyArrowPatch((0, 0), (dx, dy), arrowstyle="-|>",
                                     mutation_scale=18, linewidth=2, color=c)
            ax.add_patch(arrow)
            ax.text(dx * 1.12, dy * 1.12, label, fontsize=12, ha="center",
                    va="center", color=c)
            max_extent = max(max_extent, abs(dx), abs(dy))
        lim = max_extent * 1.5
        ax.set_xlim(-lim, lim)
        ax.set_ylim(-lim, lim)
        ax.set_aspect("equal")
        ax.axis("off")
        return _save(fig, out_path)


def circuit_sketch(components, out_path="figure.png", figsize=(6, 2.5),
                    color="deep_teal"):
    """
    components: list of (x, label, kind) placed left to right along a
    single wire, kind one of "resistor", "battery", "node". A plain,
    single-loop style sketch for illustrating a circuit concept
    (BJT bias network, a simple RC stage), not a full schematic
    capture tool. For anything with more than one loop, use
    labeled_schematic instead and draw each stage as a box.
    """
    c = _color(color)
    with plt.xkcd():
        fig, ax = plt.subplots(figsize=figsize)
        xs = [comp[0] for comp in components]
        ax.plot([min(xs) - 0.5, max(xs) + 0.5], [0, 0], linewidth=2, color=c)
        for (x, label, kind) in components:
            if kind == "resistor":
                zig_x = np.linspace(x - 0.3, x + 0.3, 7)
                zig_y = [0, 0.25, -0.25, 0.25, -0.25, 0.25, 0]
                ax.plot(zig_x, zig_y, linewidth=2, color=c)
            elif kind == "battery":
                ax.plot([x - 0.05, x - 0.05], [-0.3, 0.3], linewidth=3,
                        color=c)
                ax.plot([x + 0.05, x + 0.05], [-0.15, 0.15], linewidth=1.5,
                        color=c)
            else:
                ax.plot(x, 0, marker="o", color=c, markersize=6)
            ax.text(x, -0.55, label, fontsize=10, ha="center", color=c)
        ax.set_xlim(min(xs) - 0.7, max(xs) + 0.7)
        ax.set_ylim(-0.9, 0.6)
        ax.axis("off")
        return _save(fig, out_path)


if __name__ == "__main__":
    # Smoke test / demo figures used by sample/demo.tex
    free_body_diagram(
        forces=[
            (0, 0, 0, 1.2, "N"),
            (0, 0, 0, -1.2, "W"),
            (0, 0, 1.3, -0.3, "F"),
            (0, 0, -1.1, -0.25, "f"),
        ],
        body_label="Block",
        out_path="../sample/figures/demo_fbd.png",
    )
    x = np.linspace(0, 4, 100)
    y = -(x - 2) ** 2 + 5
    annotated_axes_region(
        x, y, shade_from=1, shade_to=3,
        title="Area under the curve, shaded region", xlabel="x", ylabel="y",
        out_path="../sample/figures/demo_region.png",
    )
    vector_diagram(
        vectors=[(1.0, 0.6, "F1"), (-0.4, 1.1, "F2"), (0.6, -0.9, "R")],
        out_path="../sample/figures/demo_vectors.png",
    )
    print("demo figures written")
