# 📊 Sorting Algorithm Visualizer

A web-based sorting algorithm visualizer built with **Python (FastAPI)** backend and **HTML/CSS/Bootstrap** frontend.  
Watch Bubble Sort, Selection Sort, and Insertion Sort work step by step with animated bar charts.

## 🎥 Demo

![Sorting Demo](Screenshot_1.jpeg)
![Sorting Demo](Screenshot_2.jpeg)

## 🛠️ Tech Stack

- **Backend:** Python, FastAPI
- **Frontend:** HTML, CSS, Bootstrap 5, JavaScript
- **No database** — pure algorithmic logic

## 🚀 How to Run

**1. Clone the repo**

```bash
git clone https://github.com/HalaMedhat/sorting-visualizer.git
cd sorting-visualizer
```

**2. Install dependencies**

```bash
pip install fastapi uvicorn
```

**3. Run the server**

```bash
python -m uvicorn main:app --reload
```

**4. Open in browser**

```
http://127.0.0.1:8000
```

## 📁 Project Structure

```
sorting-visualizer/
├── main.py       ← Python backend (algorithms + API)
├── index.html    ← Frontend (Bootstrap + JS animation)
└── README.md
```

## ⚙️ Algorithms Implemented

| Algorithm      | Time (Worst) | Time (Best) | Space | Stable |
|----------------|-------------|-------------|-------|--------|
| Bubble Sort    | O(n²)       | O(n)        | O(1)  | ✅ Yes |
| Selection Sort | O(n²)       | O(n²)       | O(1)  | ❌ No  |
| Insertion Sort | O(n²)       | O(n)        | O(1)  | ✅ Yes |

## 💡 How It Works

1. Frontend sends a request to the Python backend: `GET /api/sort?algorithm=bubble`
2. Python generates a random array of 20 elements
3. The sorting algorithm runs and records every step (comparisons, swaps)
4. All steps are returned as JSON to the frontend
5. JavaScript animates through the steps, coloring bars as they're compared and sorted



