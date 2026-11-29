# Data Structures & Algorithms in Python — Local-First Workspace

A self-contained, offline-first DSA course workspace. **No cloud dependencies, no jovian, no accounts needed.** Runs entirely on your machine.

---

## 📁 Repository Structure

```
DSA-in-Python-Jovian/
├── README.md                          # This file
├── local_pythondsa.py                 # Local test utilities (replaces jovian.pythondsa)
├── python-problem-solving-template.ipynb  # ← Start here for new problems
├── Assignments/                       # Graded exercises (complete these)
│   ├── python-binary-search-assignment.ipynb
│   ├── python-divide-and-conquer-assignment.ipynb
│   └── python-hash-tables-assignment.ipynb
├── Lessons/                           # Learning materials (study these)
│   ├── Lesson1-python-binary-search.ipynb
│   ├── python-binary-search.ipynb
│   ├── python-classes-and-linked-lists.ipynb
│   ├── python-sorting-divide-and-conquer.ipynb
│   ├── python-binary-search-trees.ipynb
│   ├── python-graph-algorithms.ipynb
│   ├── Dynamic_Programming_-_Knapsack_Problem.ipynb
│   └── Dynamic_Programming_-_Longest_Common_Subsequence.ipynb
├── Lessons/.py/                       # Pure Python scripts (LeetCode-ready)
│   ├── binarySearch.py
│   └── searchRotatedList.py
├── Projects/                          # Capstone projects
│   ├── Front-Runner-Detector.ipynb
│   ├── amazon-oa-practice.ipynb
│   └── final_project.ipynb
├── solutions/                         # ← YOUR solved versions (create this)
│   └── (your completed notebooks here)
└── .gitignore                         # Excludes outputs, checkpoints, __pycache__
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Jupyter (`pip install jupyter`)
- Git (for version control)

### Launch Options

| Method | Command | Best For |
|--------|---------|----------|
| **VS Code** (recommended) | `code .` then open `.ipynb` | Debugging, git, side-by-side |
| **Jupyter Lab** | `jupyter lab` | Full notebook UI, multiple tabs |
| **Jupyter Notebook** | `jupyter notebook` | Classic interface |
| **Terminal** | `python Lessons/.py/binarySearch.py` | Pure Python, fast iteration |

---

## 📝 The 6-Step Problem Solving Method

Every assignment follows this framework (from the course):

```python
# Step 1: State the problem clearly
# Input: ...
# Output: ...

# Step 2: Create test cases (cover edge cases!)
tests = [
    {'input': {'nums': [5, 6, 9, 0, 2, 3, 4]}, 'output': 3},
    {'input': {'nums': [1, 2, 3, 4]}, 'output': 0},
    {'input': {'nums': []}, 'output': 0},
    {'input': {'nums': [1]}, 'output': 0},
]

# Step 3: Write solution in plain English
# 1. Find the minimum element...
# 2. Its index = rotation count...

# Step 4: Implement & test
from local_pythondsa import evaluate_test_cases

def count_rotations(nums):
    # your implementation
    pass

evaluate_test_cases(count_rotations, tests)

# Step 5: Analyze complexity
time_complexity = "O(log N)"
space_complexity = "O(1)"

# Step 6: Optimize if needed → repeat steps 3-5
```

### Test Output Example
```
TEST CASE #0
Input: {'nums': [5, 6, 9, 0, 2, 3, 4]}
Expected: 3
Actual: 3
Result: PASSED

TEST CASE #1
Input: {'nums': [1, 2, 3, 4]}
Expected: 0
Actual: 0
Result: PASSED

SUMMARY: TOTAL: 4, PASSED: 4, FAILED: 0
```

---

## 🔧 Local Utilities (`local_pythondsa.py`)

Replaces `jovian.pythondsa` with zero dependencies:

```python
from local_pythondsa import (
    evaluate_test_case,    # Single test
    evaluate_test_cases,   # Multiple tests with summary
    binary_search          # Generic binary search helper
)
```

**No API keys, no network calls, no cloud saves.** Everything runs locally.

---

## 📚 Suggested Learning Path

| Phase | Topic | Notebooks | Assignment |
|-------|-------|-----------|------------|
| 1 | Binary Search & Complexity | `Lesson1-python-binary-search.ipynb`, `python-binary-search.ipynb` | `python-binary-search-assignment.ipynb` |
| 2 | Linked Lists & Classes | `python-classes-and-linked-lists.ipynb`, `Lesson1.1-python-classes-and-linked-lists.ipynb` | — |
| 3 | Divide & Conquer + Sorting | `python-sorting-divide-and-conquer.ipynb` | `python-divide-and-conquer-assignment.ipynb` |
| 4 | Hash Tables | — | `python-hash-tables-assignment.ipynb` |
| 5 | Binary Search Trees | `python-binary-search-trees.ipynb` | — |
| 6 | Graph Algorithms | `python-graph-algorithms.ipynb` | — |
| 7 | Dynamic Programming | `Knapsack`, `LCS` notebooks | — |
| 8+ | Projects | — | `Projects/final_project.ipynb` |

---

## 🎯 Working on a New Problem

```bash
# 1. Copy the template
cp python-problem-solving-template.ipynb solutions/my-problem-name.ipynb

# 2. Open in VS Code
code solutions/my-problem-name.ipynb

# 3. Work through the 6 steps
# 4. Commit your solution
git add solutions/my-problem-name.ipynb
git commit -m "Solve: my-problem-name — binary search O(log N)"
```

---

## ⚠️ Version Control Strategy (Important!)

### The Problem
Jupyter notebooks (`.ipynb`) are JSON files with:
- Cell outputs (images, large data, error traces)
- Execution counts (`execution_count: 42`)
- Metadata (kernel info, timestamps)
- **Result:** Huge diffs, merge conflicts, repo bloat

### The Solution: **`nbstripout` + Git Hooks**

#### 1. Install nbstripout (once per machine)
```bash
pip install nbstripout
nbstripout --install --global
```
This strips outputs/metadata **automatically on every `git commit`**.

#### 2. Verify it works
```bash
# Make a change to a notebook, then:
git add solutions/my-problem.ipynb
git commit -m "test"
git show HEAD:solutions/my-problem.ipynb | head -30
# Should see clean JSON without "outputs": [...] or "execution_count"
```

#### 3. What gets stripped automatically
- `outputs` arrays
- `execution_count` numbers
- `metadata` (kernelspec, language_info, etc.)
- **Preserved:** code cells, markdown, cell structure

#### 4. Alternative: Jupytext (pair .ipynb ↔ .py)
```bash
pip install jupytext
jupytext --set-formats ipynb,py solutions/my-problem.ipynb
```
- Keeps a `.py` twin file synced
- Review diffs in `.py` (clean, readable)
- Commit both; `.py` is the "source of truth" for code review

---

## 🛡️ Gitignore (Already Configured)

```gitignore
# Jupyter
.ipynb_checkpoints/
*.ipynb.checkpoints

# Python
__pycache__/
*.py[cod]
*.so
.env
.venv

# OS
.DS_Store
Thumbs.db

# IDE
.vscode/
.idea/
*.swp
```

---

## 🧪 Testing Your Solutions Locally

### Run all assignment tests
```bash
# In VS Code: open assignment → run all cells (▶▶)
# Or terminal:
cd Assignments
python -m pytest python-binary-search-assignment.ipynb --nbval  # if using pytest-nbval
```

### Quick sanity check on a function
```python
# In any notebook cell:
from local_pythondsa import evaluate_test_case
evaluate_test_case(my_function, {'input': {'arg': value}, 'output': expected})
```

---

## 📦 Dependencies

**Zero external dependencies for core work.**

Optional (install only if needed):
```bash
pip install jupyter          # For notebook interface
pip install nbstripout       # For clean git commits (highly recommended)
pip install jupytext         # For .ipynb ↔ .py sync (optional)
pip install pytest nbval     # For automated notebook testing (optional)
```

---

## 🤝 Contributing / Extending

1. **Add a new lesson:** Drop `.ipynb` in `Lessons/`
2. **Add an assignment:** Drop `.ipynb` in `Assignments/`
3. **Add a utility:** Edit `local_pythondsa.py`
4. **Share a solution:** Put in `solutions/` with descriptive name

---

## 📖 Original Course Reference

This workspace is based on **"Data Structures and Algorithms in Python"** by **Aakash N S** (Jovian.ai).

- Course: https://jovian.ai/learn/data-structures-and-algorithms-in-python
- Forum: https://jovian.ai/forum/c/data-structures-and-algorithms-in-python

> **Note:** All jovian cloud dependencies have been removed. This is a fully local, standalone version for self-paced learning.

---

## 📄 License

Personal learning workspace. Original course content © Jovian.ai / Aakash N S.