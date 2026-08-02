# Assignment 6: Medians, Order Statistics, and Elementary Data Structures

This repository contains the implementation and analysis for Assignment 6, covering selection algorithms and elementary data structures.

## Contents

- `selection_algorithms.py`: Python implementation of Randomized Selection (Quickselect) and Deterministic Selection (Median of Medians).
- `data_structures.py`: Python implementation of basic data structures including Arrays, Stacks, Queues, and Singly Linked Lists.
- `assignment6_report.docx`: A detailed report discussing the implementation, performance analysis, and empirical results.
- `selection_random.png`, `selection_sorted.png`, `selection_reverse.png`: Performance comparison charts for selection algorithms.

## How to Run

### Selection Algorithms
To run the selection algorithms and see a simple test:
```bash
python3 selection_algorithms.py
```

### Data Structures
To run the data structure implementations and see a simple test:
```bash
python3 data_structures.py
```

### Benchmarking
To reproduce the performance analysis:
1. Run the benchmark script:
   ```bash
   python3 benchmark_selection.py
   ```
2. Generate the charts:
   ```bash
   python3 visualize_selection.py
   ```

## Findings Summary
- **Randomized Selection** is generally faster in practice due to lower overhead, despite a theoretical worst-case of O(n²).
- **Deterministic Selection** provides a guaranteed O(n) worst-case time but is slower in typical cases due to the complexity of finding the median of medians.
- **Data Structures**: The choice between arrays and linked lists depends on whether fast access (Arrays) or fast insertion/deletion (Linked Lists) is prioritized.
