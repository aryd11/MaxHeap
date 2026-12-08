import random

# Generate a random array
def generate_random_array(size, min_val=1, max_val=100):
    return [random.randint(min_val, max_val) for _ in range(size)]


# Process manual input
def process_manual_input(user_input):
    try:
        return [int(x.strip()) for x in user_input.split(",")]
    except ValueError:
        raise ValueError("Please enter valid integers.")


# Maintain Max-Heap property
def heapify(arr, n, i, steps):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        parent_val, child_val = arr[i], arr[largest]         
        steps.append({
            "action": "Swap",
            "explanation": f"Swap {parent_val} and {child_val}",
            "array": arr.copy(),       
            "swap_indices": [i, largest],   
        })
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest, steps)


# Heap Sort
def heap_sort(arr):
    arr = arr.copy()
    steps = []
    n = len(arr)


    steps.append({
        "action": "Setup",
        "explanation": "The tree is ready",
        "array": arr.copy(),
        "swap_indices": [],          
        "sorted_from": n,            
    })   

    # Build Max-Heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i, steps)

    # Extract elements
    for i in range(n - 1, 0, -1):

        steps.append({
            "action": "Extract Maximum",
            "explanation": f"Move maximum element {arr[0]} to its final position index {i}.",
            "array": arr.copy(),
            "swap_indices": [0, i],
            "sorted_from": i,         
        })
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0, steps)

    steps.append({
        "action": "Complete",
        "explanation": "The array is fully sorted!",
        "array": arr.copy(),
        "swap_indices": [],
        "sorted_from": 0, 
    })

    return arr, steps

# Verify sorting correctness
def verify_sorting(arr):
    return all(arr[i] <= arr[i + 1]
               for i in range(len(arr) - 1))
