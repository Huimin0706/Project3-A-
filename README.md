# Project 3 A*

## Members
- Haiyun Chen
- Huimin Fan

## Cities that we used
- Illinois: Chicago, Rockford, Joliet, Naperville, SpringField, Peoria, Champaign, Bloomington, Moline, Quincy
- Iowa: Des Monies, Cedar Rapids, Iowa City, Davenport, Sioux City, Waterloo, Iowa City, Council Bluffs, Ames, Dubuque, Burlington

## Algorithms
- Find neighbors (n): If you are currently at the Chicago node, simply look up roads ["Chicago"] and you will get three adjacent nodes: Rockford, Naperville, and Joliet.
- Calculate actual costs (g): If you walk from Chicago to Rockford, g will increase by 92 (minutes) or 89 (miles).
- Calculate heuristics (h): When you are in Chicago and your destination is Des Moines, your code will extract the lat and lon of these two cities from Cities and use the Haversine formula to calculate the straight-line distance as the h-value.


## Reflection

|          /          |              Haiyun Chen            |     Huimin Fan    |
| :-----------------: | :---------------------------------: | :---------------: |
|  Create the World   | Choosing the best cities and routes | Finding city maps |
|    Implement A*     |             |            |
| Create an Interface |             |            |
|       Extend        |             |            |
