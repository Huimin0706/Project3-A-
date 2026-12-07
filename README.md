# Project 3 A*

## Members
- Haiyun Chen
- Huimin Fan

## How to RUN
1. Make sure Python 3 is installed;
2. Make sure both `main.py` and `world_data.json` are in the same directory;
3. Run the application with the command in VSCode: 
```bash
python main.py
```
or
```bash
py main.py
```
4. Select your starting city, destination city and optimization mode ("Fastest time" or "Shortest distance");


## File Structure
- `main.py`: The main driver containing the A* algorithm and Tkinter GUI.
- `world_data.json`: The dataset containing the coordinates of the cities and the highway connections (roads, time, distance).
- `README.md`: Documentation and reflection for the project.


## Cities Used
- Illinois: Chicago, Rockford, Joliet, Naperville, SpringField, Peoria, Champaign, Bloomington, Moline, Quincy
- Iowa: Des Monies, Cedar Rapids, Iowa City, Davenport, Sioux City, Waterloo, Iowa City, Council Bluffs, Ames, Dubuque, Burlington

## Algorithms
### Input
- `start`: The starting city (string)
- `goal`: The destination city (string)
- `mode`: The optimization mode, either "time" (lowest time) or "distance" (shortest distance)

### Output
The function returns a dictionary containing the following information:
- `path`: An array of city names representing the sequence of stops.
- `total_cost`: The total cost based on the selected mode (total time if mode is "time", total distance if mode is "distance").
- `total_time`: The total travel time regardless of the mode (minutes).
- `total_distance`: The total travel distance regardless of the mode (miles)
- `segments`: A detailed breakdown of the route, including the start city, goal city, and the specific road name for each leg of the trip.

### Core logic
- *Find neighbors (n)*: If you are currently at the Chicago node, simply look up roads ["Chicago"] and you will get three adjacent nodes: Rockford, Naperville, and Joliet.
- *Calculate actual costs (g)*: If you walk from Chicago to Rockford, g will increase by 92 (minutes) or 89 (miles).
- *Calculate heuristics (h)*: When you are in Chicago and your destination is Des Moines, your code will extract the lat and lon of these two cities from Cities and use the Haversine formula to calculate the straight-line distance as the h-value.


## Contributions

| /  | Haiyun Chen | Huimin Fan |
| :-----------------: | :---------------------------------: | :---------------: |
| **Create the World** | Collected Illinois city data & routes | Collected Iowa city data & routes |
| **Implement A*** | Implemented A* and haversine | Verified graph connectivity |
| **Create an Interface** | Connected GUI to A* | Designed GUI layout |