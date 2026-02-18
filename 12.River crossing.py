from collections import deque

start = (3, 3, 'L')
goal = (0, 0, 'R')

def valid(mL, cL):
    mR, cR = 3 - mL, 3 - cL
    if mL < 0 or mL > 3 or cL < 0 or cL > 3:
        return False
    if (mL > 0 and mL < cL) or (mR > 0 and mR < cR):
        return False
    return True

def successors(state):
    mL, cL, boat = state
    moves = [(1,0),(2,0),(0,1),(0,2),(1,1)]
    next_states = []

    for m, c in moves:
        if boat == 'L':
            ns = (mL - m, cL - c, 'R')
        else:
            ns = (mL + m, cL + c, 'L')

        if valid(ns[0], ns[1]):
            next_states.append(ns)

    return next_states

def bfs(start, goal):
    queue = deque([(start, [start])])
    visited = set()

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path

        visited.add(state)

        for nxt in successors(state):
            if nxt not in visited:
                queue.append((nxt, path + [nxt]))
    return None

solution = bfs(start, goal)

if solution:
    print("Solution Path:")
    for s in solution:
        print(s)
else:
    print("No solution found.")
