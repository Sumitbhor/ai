
world = [
    ["S", ".", ".", "#"],
    [".", "#", ".", "."],
    [".", ".", "#", "#"],
    ["#", ".", ".", "G"]
]

start= (0, 0)

goal = (3, 3)

position = start

visited = {start}

known = {start: "Free"}

route = [start]


moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]

while route:

  
    
    if position == goal:
        print("Goal reached!")
        break

    next_position = None

   
    
    for dr, dc in moves:

        nr = position[0] + dr
        nc = position[1] + dc

        
        
        if not (0 <= nr < 4 and 0 <= nc < 4):
            continue

        neighbor = (nr, nc)

        
        if neighbor not in known:
            if world[nr][nc] == "#":
                known[neighbor] = "Blocked"
            else:
                known[neighbor] ="Free"
            
        if known[neighbor] == "Free" and neighbor not in visited:
            next_position = neighbor
            break

    if next_position is not None:

        position = next_position
        visited.add(position)
        route.append(position)

        print("Move to:", position)

    elif len(route) > 1:

        route.pop()
        position = route[-1]

        print("Backtrack to:", position)

    else:
        print("Goal cannot be reached.")
        break

if position == goal:
    print("\nFinal path:", route)
    print("Total moves in final path:", len(route) - 1)
else:
    print("\nGoal cannot be reached.")

print("Visited cells:", sorted(visited))

print(
    "Known blocked cells:",
    sorted(p for p in known if known[p] == "Blocked")
)
