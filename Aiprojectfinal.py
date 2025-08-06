import heapq

DIRECTIONS = [('U', -1, 0), ('D', 1, 0), ('L', 0, -1), ('R', 0, 1)]

def manhattan(p1, p2):
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

def heuristic(pos, goals):
    return min(manhattan(pos, goal) for goal in goals)

def a_star_search(grid, start, goals):
    rows, cols = len(grid), len(grid[0])
    visited = set()
    pq = []
    heapq.heappush(pq, (heuristic(start, goals), 0, start, ""))

    while pq:
        f, g, current, path = heapq.heappop(pq)
        if current in visited:
            continue
        visited.add(current)

        if current in goals:
            return path

        for move, dx, dy in DIRECTIONS:
            nx, ny = current[0] + dx, current[1] + dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] != 1:
                heapq.heappush(pq, (g + 1 + heuristic((nx, ny), goals), g + 1, (nx, ny), path + move))

    return "No Path Found"

def read_input(filename):
    with open(filename) as f:
        lines = [line.strip() for line in f if line.strip()]
    r, c = map(int, lines[0].split())
    sx, sy = map(int, lines[1].split())
    num_goals = int(lines[2])
    goals = [tuple(map(lambda x: int(x)-1, line.split())) for line in lines[3:3+num_goals]]
    num_blocks = int(lines[3+num_goals])
    blocks = [tuple(map(lambda x: int(x)-1, line.split())) for line in lines[4+num_goals:]]

    grid = [[0 for _ in range(c)] for _ in range(r)]
    for x, y in blocks:
        grid[x][y] = 1

    start = (sx - 1, sy - 1)
    return grid, start, set(goals)

def write_output(filename, path):
    with open(filename, "w") as f:
        f.write(path + "\n")

def main():
    for i in range(1, 4):
        input_file = f"input{i}.txt"
        output_file = f"output{i}.txt"
        grid, start, goals = read_input(input_file)
        path = a_star_search(grid, start, goals)
        write_output(output_file, path)

if __name__ == "__main__":
    main()
