from __future__ import annotations

import math
from typing import Iterable, Sequence

import streamlit as st


# ---------------------------------------------------------------------------
# Palette & layout  (SMALL — proporsional)
# ---------------------------------------------------------------------------
CANVAS_WIDTH = 750
LEVEL_HEIGHT = 85
MARGIN = 30

FONT_SIZE = 12
NODE_WIDTH = 0.5
EDGE_PENWIDTH = 1.3
ARROWSIZE = 0.5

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
def infer_state(step, prev_array, total_steps):
    arr = list(step["array"])
    n = len(arr)
    action_raw = str(step.get("action", "")).lower()

    if "extract" in action_raw:
        action = "extract"
    elif "swap" in action_raw:
        action = "swap"
    elif "compare" in action_raw or "heapify" in action_raw:
        action = "compare"
    else:
        action = action_raw

    highlight = _sanitize_indices(step.get("swap_indices"), n)

    # Use explicit sorted boundary when provided, else infer for extract
    if "sorted_from" in step:
        heap_size = step["sorted_from"]
    elif action == "extract":
        # monotone boundary from the right: find first index where arr[k] <= arr[k+1]
        heap_size = n
        for k in range(n - 1, -1, -1):
            if k == n - 1 or arr[k] <= arr[k + 1]:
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
        f'  node  [shape=circle, style=filled, fontname="Helvetica", '
        f'fontsize={FONT_SIZE}, width={NODE_WIDTH}, fixedsize=true];',
        f'  edge  [color="{COLOR_EDGE}", penwidth={EDGE_PENWIDTH}, '
        f'arrowsize={ARROWSIZE}];',
    ]

    for i, val in enumerate(array):
        x, y = _node_position(i, width)
        if i in highlight:
            fill, border, pen = hi_fill, hi_border, 2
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
                color, pen = hi_border, 2
            else:
                color, pen = COLOR_EDGE, EDGE_PENWIDTH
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
    st.graphviz_chart(dot, use_container_width=False)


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