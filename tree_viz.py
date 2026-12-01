"""
tree_viz.py — Binary tree visualization for the Max-Heap Sort Visualizer.

Member 3 deliverable. Public API:

    build_dot(array, heap_size, highlight_indices, action) -> str
        Pure function. Returns a Graphviz DOT string. Unit-testable offline.

    draw_heap_tree(array, heap_size, highlight_indices, action) -> None
        Streamlit entry point. Call from app.py.

    draw_array_strip(array, heap_size, highlight_indices) -> None
        Optional flat-array view below the tree.

Step schema consumed (from heap.py):
    {
        "index":       int,
        "array":       list[int],          # snapshot AFTER the step
        "action":      str,                # compare|swap|heapify|extract|sorted|done
        "indices":     list[int],          # nodes to highlight
        "heap_size":   int,                # indices >= heap_size are sorted
        "explanation": str,
    }

Color legend:
    blue   -> active heap
    green  -> sorted region
    amber  -> comparing
    red    -> swapping / extracting
"""

from __future__ import annotations

import math
from typing import Iterable, Sequence

import streamlit as st


# ---------------------------------------------------------------------------
# Palette & layout constants
# ---------------------------------------------------------------------------
CANVAS_WIDTH = 900
LEVEL_HEIGHT = 110
MARGIN = 60
NODE_RADIUS = 0.6

COLOR_HEAP_FILL = "#BBDEFB"
COLOR_HEAP_BORDER = "#1565C0"
COLOR_SORTED_FILL = "#C8E6C9"
COLOR_SORTED_BORDER = "#A5D6A7"
COLOR_COMPARE_FILL = "#FFD54F"
COLOR_COMPARE_BORDER = "#E65100"
COLOR_SWAP_FILL = "#EF5350"
COLOR_SWAP_BORDER = "#B71C1C"
COLOR_EDGE = "#90A4AE"

SWAP_ACTIONS = {"swap", "extract"}
COMPARE_ACTIONS = {"compare", "heapify"}


# ---------------------------------------------------------------------------
# Layout helpers
# ---------------------------------------------------------------------------
def _node_position(index: int, width: int = CANVAS_WIDTH,
                   level_height: int = LEVEL_HEIGHT,
                   margin: int = MARGIN) -> tuple[float, float]:
    """Return (x, y) for array index `index` in a complete binary tree layout.

    Node i sits at level L = floor(log2(i+1)), position p = i - (2**L - 1)
    within that level. This guarantees a symmetric, crossing-free layout.
    """
    if index < 0:
        raise ValueError("index must be non-negative")
    level = int(math.log2(index + 1))
    pos_in_level = index - (2 ** level - 1)
    slots = 2 ** level
    x = (pos_in_level + 0.5) * (width / slots)
    y = margin + level * level_height
    return x, y


def _canvas_height(n: int, level_height: int = LEVEL_HEIGHT,
                   margin: int = MARGIN) -> int:
    if n <= 0:
        return margin * 2
    depth = int(math.log2(n))
    return margin * 2 + depth * level_height


def _sanitize_indices(indices: Iterable[int] | None, n: int) -> set[int]:
    """Drop any index that isn't a real node position."""
    if not indices:
        return set()
    return {i for i in indices if isinstance(i, int) and 0 <= i < n}


# ---------------------------------------------------------------------------
# Pure renderer
# ---------------------------------------------------------------------------
def build_dot(
    array: Sequence[int],
    heap_size: int | None = None,
    highlight_indices: Iterable[int] | None = None,
    action: str = "",
    width: int = CANVAS_WIDTH,
) -> str:
    """Return a Graphviz DOT string for the current heap state.

    Parameters
    ----------
    array             : current array snapshot (heap + sorted region)
    heap_size         : number of elements still in the heap; if None, len(array)
    highlight_indices : node indices to highlight (compared / swapped / etc.)
    action            : current step action, drives highlight color
    width             : canvas width in pixels
    """
    n = len(array)
    if n == 0:
        return "digraph Heap { bgcolor=\"transparent\"; }"

    if heap_size is None:
        heap_size = n
    heap_size = max(0, min(heap_size, n))

    highlight = _sanitize_indices(highlight_indices, n)
    height = _canvas_height(n)

    # Highlight color depends on the action.
    if action in SWAP_ACTIONS:
        hi_fill, hi_border = COLOR_SWAP_FILL, COLOR_SWAP_BORDER
    elif action in COMPARE_ACTIONS:
        hi_fill, hi_border = COLOR_COMPARE_FILL, COLOR_COMPARE_BORDER
    else:
        # Fallback (e.g. "sorted"/"done"): still highlight softly.
        hi_fill, hi_border = COLOR_COMPARE_FILL, COLOR_COMPARE_BORDER

    lines: list[str] = [
        "digraph Heap {",
        f'  graph [rankdir=TB, bgcolor="transparent", '
        f'size="{width},{height}", margin=0];',
        '  node  [shape=circle, style=filled, fontname="Helvetica", '
        'fontsize=14, width=0.6, fixedsize=true];',
        f'  edge  [color="{COLOR_EDGE}", penwidth=1.5, arrowsize=0.6];',
    ]

    # Nodes — precedence: highlight > sorted > active heap
    for i, val in enumerate(array):
        x, y = _node_position(i, width)
        if i in highlight:
            fill, border, pen = hi_fill, hi_border, 3
            font_color = "#000000"
        elif i >= heap_size:
            fill, border, pen = COLOR_SORTED_FILL, COLOR_SORTED_BORDER, 1
            font_color = "#555555"
        else:
            fill, border, pen = COLOR_HEAP_FILL, COLOR_HEAP_BORDER, 1
            font_color = "#000000"

        lines.append(
            f'  n{i} [label="{val}", pos="{x},{-y}!", '
            f'fillcolor="{fill}", color="{border}", penwidth={pen}, '
            f'fontcolor="{font_color}"];'
        )

    # Edges — emphasized when both endpoints are highlighted
    for i in range(n):
        for child in (2 * i + 1, 2 * i + 2):
            if child >= n:
                continue
            if i in highlight and child in highlight:
                color, pen = hi_border, 3
            else:
                color, pen = COLOR_EDGE, 1.5
            lines.append(
                f'  n{i} -> n{child} [color="{color}", penwidth={pen}];'
            )

    lines.append("}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Streamlit entry points
# ---------------------------------------------------------------------------
def draw_heap_tree(
    array: Sequence[int],
    heap_size: int | None = None,
    highlight_indices: Iterable[int] | None = None,
    action: str = "",
) -> None:
    """Render the heap as a binary tree inside Streamlit."""
    if not array:
        st.info("No array loaded yet — generate one above to begin.")
        return

    if len(array) > 31:
        st.warning(
            f"Tree has {len(array)} nodes (> 5 levels). Layout is still "
            "correct but may be dense — reduce size for readability."
        )

    dot = build_dot(array, heap_size, highlight_indices, action)
    # `engine=dot` keeps graphviz from picking a different layout that
    # would ignore our explicit `pos=` attributes.
    st.graphviz_chart(dot, use_container_width=True)


def draw_array_strip(
    array: Sequence[int],
    heap_size: int | None = None,
    highlight_indices: Iterable[int] | None = None,
) -> None:
    """Optional: flat array view under the tree, same color coding."""
    if not array:
        return

    n = len(array)
    if heap_size is None:
        heap_size = n
    heap_size = max(0, min(heap_size, n))
    highlight = _sanitize_indices(highlight_indices, n)

    cols = st.columns(n)
    for i, (col, val) in enumerate(zip(cols, array)):
        if i in highlight:
            col.markdown(f":orange[**{val}**]")
        elif i >= heap_size:
            col.markdown(f":green[{val}]")
        else:
            col.markdown(f"{val}")

    st.caption(
        "🟦 active heap · 🟩 sorted · 🟨 comparing · 🟥 swapping"
    )
