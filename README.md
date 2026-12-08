
# 🌳 Heap Sort Visualizer

An interactive, step-by-step visualization of the **Max-Heap** data structure and the **Heap Sort** algorithm.

🔗 **Live Demo:** [https://maxheapviz.streamlit.app]

## Why We Built This

We wanted to bridge the gap between the *Data Structures* course, where the Max-Heap is introduced through abstract concepts such as array indices, binary tree properties, and heap operations, and the *Programming Algorithms* course, where Heap Sort is implemented through code, loops, comparisons, and swaps.

Understanding the theory does not always mean knowing how to translate it into code. Students often need to mentally connect the algorithm's implementation with its underlying data structure.

This project aims to make that connection easier by putting the algorithm's execution and its visual representation side by side. Users can follow every comparison, swap, and extraction while observing how the binary tree and array representation change throughout the sorting process.

More importantly, we want this project to become a reusable learning resource for future students. Instead of only reading about Heap Sort, they can interact with it, experiment with different inputs, and actually see how the algorithm works.

## What It Does

- **Interactive Execution:** Step forward and backward through the sorting process at your own pace.
- **Dual Visualization:** Display the binary tree and the corresponding array representation simultaneously.
- **Color-Coded Operations:** Use different colors to distinguish the active heap, sorted elements, comparisons, and swaps.
- **Custom Inputs:** Generate random arrays or enter your own values manually.
- **Step-by-Step Explanations:** Understand what happens at each stage of the algorithm and why.
- **Verified Correctness:** Check the final result using `verify_sorting()` to ensure the array is sorted correctly.

## What You Can Learn

Through this visualizer, students can explore:

- Max-Heap properties and binary tree structure.
- Array representation of a binary heap.
- Bottom-up heap construction.
- Heapify and sift-down operations.
- Maximum-element extraction.
- The relationship between theoretical data structures and their programming implementation.
- How Heap Sort produces an ascending sequence using a Max-Heap.

## How It Works

The project is organized into three main components:

1. **`heap.py` — Algorithm Module**

   Handles the Max-Heap implementation and Heap Sort algorithm. It processes user inputs, performs comparisons and swaps, and records the sorting process step by step.

2. **`tree_viz.py` — Visualization Module**

   Handles the binary tree representation and visualizes the heap structure. It highlights relevant elements and distinguishes between the active heap and the sorted portion.

3. **`app.py` — Application Module**

   Provides the Streamlit user interface, manages user interactions, and connects the algorithm and visualization modules into one interactive learning experience.

By separating the algorithm, visualization, and user interface, each component has a clear responsibility, making the project easier to understand, maintain, and improve.

## Technologies Used

- **Python** — Algorithm implementation and application logic.
- **Streamlit** — Interactive web application interface.
- **Graphviz** — Binary tree visualization.

## Project Structure

```text
MaxHeap/
│
├── app.py
├── heap.py
├── tree_viz.py
└── requirements.txt
```

## Our Learning Philosophy

We believe that understanding an algorithm should go beyond memorizing its steps or reading its implementation.

Students should be able to connect theoretical concepts with actual code, observe how an algorithm behaves, and understand the reasoning behind every operation.

**Heap Sort Visualizer was built to turn theoretical knowledge into practical understanding through interactive learning.**

We hope this project can help current and future students explore data structures and algorithms in a more visual, practical, and engaging way.

## Contributors

Developed collaboratively as a course project, with responsibilities divided across:

- **Algorithm Development** — Max-Heap and Heap Sort implementation.
- **Application Development** — User interface, interaction, and execution controls.
- **Visualization Development** — Binary tree representation and visual explanations.



