# 🌳 Heap Sort Visualizer

An interactive, step-by-step visualization of the **Max-Heap** data structure and the **Heap Sort** algorithm.

## Why we built this

We wanted to bridge the gap between the *Data Structures* course (where the Max-Heap is taught as abstract array indices and tree properties) and the *Programming Algorithms* course (where Heap Sort is taught as a set of loops and swaps). 

Usually, you have to mentally map the code to the tree. This app puts them side-by-side. You can step through every comparison, swap, and extraction, watching the binary tree and the flat array update in perfect sync. It’s built to be a reusable learning artifact for future cohorts—press **Next**, and actually *see* the algorithm work.

## What it does

- **Interactive execution:** Step forward and backward through the sort.
- **Dual view:** Shows the binary tree and the flat array strip simultaneously.
- **Color-coded logic:** Nodes change color to show what's happening (🔵 Active, 🟢 Sorted, 🔴 Swapping).
- **Verified correctness:** Doesn't just look sorted; `verify_sorting()` actually checks the final array.
- **Custom inputs:** Generate random arrays or enter your own (2–20 integers).

## How it works

We separated the logic into three clean layers:
1. **`heap.py`** — The pure algorithm. It sorts the array and records every step as a structured dictionary.
2. **`tree_viz.py`** — The pure renderer. It takes the step data and generates the Graphviz visualization (no guessing or array-diffing).
3. **`app.py`** — The Streamlit UI. It handles the navigation and displays the state.
