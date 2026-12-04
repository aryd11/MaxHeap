"""
tree_viz.py — Binary tree visualization for the Max-Heap Sort Visualizer.

Cocok langsung dengan heap.py yang menghasilkan step:
    {
        "action":      "Swap" | "Extract Maximum",
        "explanation": str,
        "array":       list[int],   # snapshot SETELAH operasi
    }

Public API:
    build_dot(array, heap_size, highlight_indices, action) -> str
    draw_heap_tree(array, heap_size, highlight_indices, action) -> None
    draw_array_strip(array, heap_size, highlight_indices) -> None
    infer_state(step, prev_array, total_steps) -> dict
        Helper: menebak heap_size & highlight dari step heap.py.
"""

from __future__ import annotations

import math
from typing import Iterable, Sequence

import streamlit as st


# ---------------------------------------------------------------------------
# Palette & layout
# ---------------------------------------------------------------------------
CANVAS_WIDTH = 900
LEVEL_HEIGHT = 110
MARGIN = 60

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
    if not indices:
        return set()
    return {i for i in indices if isinstance(i, int) and 0 <= i < n}


# ---------------------------------------------------------------------------
# Adapter: tebak heap_size + highlight dari step heap.py
# ---------------------------------------------------------------------------
def infer_state(step: dict, prev_array: Sequence[int] | None,
                total_steps: int) -> dict:
    """Karena heap.py tidak menyimpan indices/heap_size, kita tebak dari
    perbedaan antara prev_array dan step['array'].

    Returns dict siap dipakai build_dot:
        { "array", "heap_size", "highlight_indices", "action" }
    """
    arr = list(step["array"])
    n = len(arr)
    action_raw = str(step.get("action", "")).lower()

    # Normalisasi action -> "swap" | "extract" | "compare"
    if "extract" in action_raw:
        action = "extract"
    elif "swap" in action_raw:
        action = "swap"
    elif "compare" in action_raw or "heapify" in action_raw:
        action = "compare"
    else:
        action = action_raw

    # Tebak highlight: index yang nilainya berubah antara prev & current
    highlight: list[int] = []
    if prev_array is not None and len(prev_array) == n:
        highlight = [i for i in range(n) if prev_array[i] != arr[i]]

    # Tebak heap_size:
    # - "extract" -> setelah extract, posisi terakhir sudah sorted.
    # - selain itu -> heap penuh (belum ada yang final di step itu).
    if action == "extract":
        # cari index terakhir yang sudah "terkunci" (sorted region di kanan)
        # gunakan heuristik: index terbesar di mana arr masih menurun dari kanan
        heap_size = n
        for k in range(n - 1, -1, -1):
            if k == n - 1:
                heap_size = k
                continue
            if arr[k] <= arr[k + 1]:
                heap_size = k
            else:
                break
    else:
        heap_size = n

    return {
        "array": arr,
        "heap_size": heap_size,
        "highlight_indices": highlight,
        "action": action,
    }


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
    n = len(array)
    if n == 0:
        return 'digraph Heap { bgcolor="transparent"; }'

    if heap_size is None:
        heap_size = n
    heap_size = max(0, min(heap_size, n))

    highlight = _sanitize_indices(highlight_indices, n)
    height = _canvas_height(n)

    if action in SWAP_ACTIONS:
        hi_fill, hi_border = COLOR_SWAP_FILL, COLOR_SWAP_BORDER
    elif action in COMPARE_ACTIONS:
        hi_fill, hi_border = COLOR_COMPARE_FILL, COLOR_COMPARE_BORDER
    else:
        hi_fill, hi_border = COLOR_COMPARE_FILL, COLOR_COMPARE_BORDER

    lines: list[str] = [
        "digraph Heap {",
        f'  graph [rankdir=TB, bgcolor="transparent", '
        f'size="{width},{height}", margin=0];',
        '  node  [shape=circle, style=filled, fontname="Helvetica", '
        'fontsize=14, width=0.6, fixedsize=true];',
        f'  edge  [color="{COLOR_EDGE}", penwidth=1.5, arrowsize=0.6];',
    ]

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
    if not array:
        st.info("No array loaded yet — generate one above to begin.")
        return

    if len(array) > 31:
        st.warning(
            f"Tree has {len(array)} nodes (> 5 levels). Layout is still "
            "correct but may be dense — reduce size for readability."
        )

    dot = build_dot(array, heap_size, highlight_indices, action)
    st.graphviz_chart(dot, use_container_width=True)


def draw_array_strip(
    array: Sequence[int],
    heap_size: int | None = None,
    highlight_indices: Iterable[int] | None = None,
) -> None:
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
            col.markdown(f":red[**{val}**]")
        elif i >= heap_size:
            col.markdown(f":green[{val}]")
        else:
            col.markdown(f"{val}")

    st.caption(
        "🟦 active heap · 🟩 sorted · 🟨 comparing · 🟥 swapping"
    )