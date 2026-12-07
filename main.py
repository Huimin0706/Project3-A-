import tkinter as tk
from tkinter import ttk, messagebox
import json
import math
import heapq
from functools import partial

# =================== Loading Data ===================
def load_data(filename='world_data.json'):
    """
    Loads the city and road network data from a JSON file.
    Args: 
        filename (str): The path to the JSON file.
    Returns:
        tuple: A tuple containing two dictionaries (cities, roads).
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            data = json.load(file)
        return data['cities'], data['roads']
    except FileNotFoundError:
        messagebox.showerror("Error", f"Could not find {filename}. Please ensure it is in the same folder.")
        exit()

CITIES, ROADS = load_data()

def haversine(lat1, lon1, lat2, lon2):
    """
    Calculates the great-circle distance between two points on Earth using the Haversine formula.
    This is used as the heuristic function(h) to estimate the remaining distance to the goal.
    Args:
        R (float): Radius of the earth (miles)
        r1, r2 (float): Convert latitude from degrees to radians
        dlat (float): The difference of latitude
        dlon (float): The difference of longtitude
        a (float): The core of the Haversine formula
        c (float): calculate the central angel between two points using atan2 for numerical stability.
    
    Returns:
        Distance (float) = Earth's radius * central angle: Distance between the two points in miles.
    """
    R = 3958.8
    r1, r2 = math.radians(lat1), math.radians(lat2)
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2) ** 2 + math.cos(r1) * math.cos(r2) * math.sin(dlon/2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

def heuristic(city_a, city_b, mode):
    """
    Calculates the estimated cost (h-value) from the current city to the goal city.
    In "Distance" mode, it returns the straight-line distance in miles.
    In "Fastest time" mode, it converts the distance to time (minutes) 
    assuming a maximum speed of 70 mph to ensure the heuristic is admissible.
    Args:
        city_a (str): The name of the current city.
        city_b (str): The name of the goal city.
        mode (str): The optimization mode ("Fastest time" or "Distance").
    Returns:
        float: The estimated cost (h-value).
    """
    lat1, lon1 = CITIES[city_a]['lat'], CITIES[city_a]['lon']
    lat2, lon2 = CITIES[city_b]['lat'], CITIES[city_b]['lon']
    dist = haversine(lat1, lon1, lat2, lon2)

    if mode == "Distance":
        return dist
    else:
        # Assuming max speed of 70 mph to ensure admissibility
        return (dist / 70.0) * 60

# =================== Algorithms ===================
def A_star(start, goal, mode="Fastest time"):
    """
    Executes the A* search algorithm to find the optimal path between two cities.
    Args:
        start (str): The starting city name (e.g., "Chicago, IL").
        goal (str): The destination city name (e.g., "Des Moines, IA").
        mode (str): The optimization mode ("Fastest time" or "Distance").
    Returns:
        tuple: (result_dict, error_message)
            - If successful, result_dict contains 'path', 'segments', 'total_time', 
              'total_distance', 'total_cost', and 'mode'. error_message is None.
            - If failed, result_dict is None, and error_message contains the reason.
    """
    start = start.split(',')[0].strip()
    goal = goal.split(',')[0].strip()

    if start not in CITIES or goal not in CITIES:
        return None, "City not found in dataset."

    open_list = [(0, start)]
    g_scores = {city: float('inf') for city in CITIES}
    g_scores[start] = 0
    came_from = {}

    while open_list:
        _, current = heapq.heappop(open_list)
        if current == goal:
            break

        edges = ROADS.get(current, [])
        idx = 0
        while idx < len(edges):
            edge = edges[idx]
            neighbor = edge['to']
            if mode == "Fastest time":
                step_cost = edge['time']
            else:
                step_cost = edge['distance']
            tentative_g = g_scores[current] + step_cost
            if tentative_g < g_scores[neighbor]:
                came_from[neighbor] = current
                g_scores[neighbor] = tentative_g

                h = heuristic(neighbor, goal, mode)
                f = tentative_g + h
                heapq.heappush(open_list, (f, neighbor))
            idx += 1

    if goal not in came_from and start != goal:
        return None, "No path found between these cities."

    # Reconstruct path
    path = [goal]
    current = goal
    while current != start:
        current = came_from[current]
        path.append(current)
    path.reverse()

    # Calculate totals and segments
    total_time = 0
    total_distance = 0
    segments = []
    i = 0
    while i < len(path) - 1:
        city_a = path[i]
        city_b = path[i+1]
        edges_a = ROADS[city_a]
        j = 0
        while j < len(edges_a):
            if edges_a[j]['to'] == city_b:
                total_time += edges_a[j]['time']
                total_distance += edges_a[j]['distance']
                segments.append((city_a, city_b, edges_a[j]['road']))
                break
            j += 1
        i += 1

    if mode == "Fastest time":
        total_cost = total_time
    else:
        total_cost = total_distance

    return {
        "path": path,
        "segments": segments, 
        "total_time": total_time,
        "total_distance": total_distance,
        "total_cost": total_cost,
        "mode": mode
    }, None

def on_search(start_combo, goal_combo, objective_var, output_text):
    """
    Event handler triggered when the "Find Route" button is clicked.
    It retrieves the user's selections, runs the A* algorithm, and updates 
    the Tkinter Text widget with the formatted route details.
    Args:
        start_combo (ttk.Combobox): The combobox containing the start city.
        goal_combo (ttk.Combobox): The combobox containing the goal city.
        objective_var (tk.StringVar): The variable holding the selected optimization mode.
        output_text (tk.Text): The text widget where the results will be displayed.
    """
    start = start_combo.get()
    goal = goal_combo.get()
    mode = objective_var.get()

    if start == goal:
        messagebox.showinfo("Info", "Start and destination are the same!")
        return

    result, error = A_star(start, goal, mode)

    output_text.config(state="normal")
    output_text.delete(1.0, tk.END)

    if error:
        output_text.insert(tk.END, f"Error: {error}")
    else:
        output_text.insert(tk.END, "ROUTE FOUND:\n")
        output_text.insert(tk.END, "-" * 50 + "\n")
        
        idx = 0
        while idx < len(result['segments']):
            seg = result['segments'][idx]
            output_text.insert(tk.END, f" {idx+1}. {seg[0]} -> {seg[1]}  [via {seg[2]}]\n")
            idx += 1
        
        output_text.insert(tk.END, "-" * 50 + "\n")
        output_text.insert(tk.END, f"Total Time: {result['total_time']} mins\n")
        output_text.insert(tk.END, f"Total Distance: {result['total_distance']} miles\n")
        
        if result['mode'] == "Fastest time":
            output_text.insert(tk.END, f"Optimized Cost: {result['total_cost']} mins (Fastest Route)\n")
        else:
            output_text.insert(tk.END, f"Optimized Cost: {result['total_cost']} miles (Shortest Route)\n")

    output_text.config(state="disabled")

# =================== User Interface ===================
def UI():
    root = tk.Tk()
    root.title("A* Road Navigator")
    root.geometry("700x600")
    root.configure(padx=20, pady=20)

    tk.Label(root, text="A* Road Navigator", font=("Helvetica", 18, "bold")).pack(anchor='w')
    tk.Label(root, text="Illinois + Iowa Highway Network", foreground="#666666").pack(anchor="w", pady=(0, 15))

    city_list = []
    items_list = list(CITIES.items())
    idx = 0
    while idx < len(items_list):
        city, data = items_list[idx]
        state_abbr = "IL" if data['state'] == "Illinois" else "IA"
        city_list.append(f"{city}, {state_abbr}")
        idx += 1
    city_list.sort()

    form = tk.Frame(root)
    form.pack(fill="x", pady=10)

    start_var = tk.StringVar(value="Chicago, IL")
    goal_var = tk.StringVar(value="Des Moines, IA")

    tk.Label(form, text="From:").grid(row=0, column=0, sticky="w", padx=(0, 5))
    start_combo = ttk.Combobox(form, textvariable=start_var, values=city_list, state="readonly", width=20)
    start_combo.grid(row=0, column=1, sticky="w")

    tk.Label(form, text="To:").grid(row=0, column=2, sticky="w", padx=(20, 5))
    goal_combo = ttk.Combobox(form, textvariable=goal_var, values=city_list, state="readonly", width=20)
    goal_combo.grid(row=0, column=3, sticky="w")

    objective_var = tk.StringVar(value="Fastest time")
    obj_row = tk.Frame(root)
    obj_row.pack(fill="x", pady=15)
    tk.Label(obj_row, text="Optimize for:").pack(side="left", padx=(0, 10))
    
    tk.Radiobutton(obj_row, text="Fastest time", variable=objective_var, value="Fastest time").pack(side="left", padx=10)
    tk.Radiobutton(obj_row, text="Shortest distance", variable=objective_var, value="Distance").pack(side="left", padx=10)

    box = tk.Frame(root)
    box.pack(fill="both", expand=True)
    
    output_text = tk.Text(box, wrap="word", font=("Courier", 10), state="disabled", background="#fcfcfc", padx=10, pady=10)
    scroll = tk.Scrollbar(box, orient="vertical", command=output_text.yview)
    output_text.configure(yscrollcommand=scroll.set)
    
    output_text.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")

    btn = tk.Button(root, text="Find Route", bg="#0078D7", fg="white", font=("Helvetica", 10, "bold"), pady=5)
    action_with_args = partial(on_search, start_combo, goal_combo, objective_var, output_text)
    btn.config(command=action_with_args)
    btn.pack(pady=10, before=box)

    root.mainloop()

if __name__ == "__main__":
    UI()