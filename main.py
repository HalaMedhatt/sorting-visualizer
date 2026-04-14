"""
Algorithm Visualizer

"""

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import random
import copy

app = FastAPI()


# ── SORTING ALGORITHMS ──────────────────────────────────────
# Each function takes a list, returns a list of steps.
# Each step = {"array": [...], "comparing": [i, j], "message": "..."}

def bubble_sort(arr):
    """
    Bubble Sort — O(n²)
    Compare neighbors, swap if wrong order. Repeat.
    """
    steps = []
    n = len(arr)                          

    for i in range(n):                    
        for j in range(n - i - 1):        
            steps.append({
                "array": arr[:],          # arr[:] copies the list 
                "comparing": [j, j + 1],
                "sorted": list(range(n - i, n)),
                "message": f"Comparing {arr[j]} and {arr[j+1]}"
            })

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]   # swap 

    steps.append({"array": arr[:], "comparing": [], "sorted": list(range(n)), "message": " Done!"})
    return steps


def selection_sort(arr):
    """
    Selection Sort — O(n²)
    Find minimum, put it at the front. Repeat.
    """
    steps = []
    n = len(arr)

    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            steps.append({
                "array": arr[:],
                "comparing": [min_idx, j],
                "sorted": list(range(i)),
                "message": f"Is {arr[j]} < {arr[min_idx]}?"
            })
            if arr[j] < arr[min_idx]:
                min_idx = j

        arr[i], arr[min_idx] = arr[min_idx], arr[i]

    steps.append({"array": arr[:], "comparing": [], "sorted": list(range(n)), "message": " Done!"})
    return steps


def insertion_sort(arr):
    """
    Insertion Sort — O(n²)
    Take each element, insert it in the right position.
    """
    steps = []
    n = len(arr)

    for i in range(1, n):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            steps.append({
                "array": arr[:],
                "comparing": [j, j + 1],
                "sorted": [],
                "message": f"Shifting {arr[j+1]} right"
            })
            j -= 1

        arr[j + 1] = key

    steps.append({"array": arr[:], "comparing": [], "sorted": list(range(n)), "message": " Done!"})
    return steps


# ── API ENDPOINTS ────────────────────────────────────────────

@app.get("/api/sort")
async def sort(algorithm: str = "bubble"):
    """
    Generate a random array, sort it, return all steps.
    Called by the frontend with: fetch('/api/sort?algorithm=bubble')
    """
    arr = random.sample(range(1, 21), 20)  # fixed: 20 random numbers from 1-20

    # dict of functions — like a map<string, function> in C++
    algorithms = {
        "bubble": bubble_sort,
        "selection": selection_sort,
        "insertion": insertion_sort,
    }

    func = algorithms.get(algorithm, bubble_sort)  # .get() with default — no KeyError
    steps = func(copy.deepcopy(arr))               

    return {"original": arr, "steps": steps}


@app.get("/", response_class=HTMLResponse)
async def home():
    """Serve the HTML page."""
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()
