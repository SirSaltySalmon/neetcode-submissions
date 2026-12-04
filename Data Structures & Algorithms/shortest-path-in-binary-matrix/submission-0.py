class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        if grid[0][0] != 0 or grid[ROWS - 1][COLS - 1] != 0:
            return -1
        queue = deque()
        visit = set()
        queue.append((0,0))
        visit.add((0,0))

        length = 1
        while queue:
            for i in range(len(queue)):
                r, c = queue.popleft()
                if r == ROWS - 1 and c == COLS - 1:
                    return length
                neighbor_dirs = [[0,1],[1,0],[0,-1],[-1,0],[1,1],[1,-1],[-1,1],[-1,-1]]
                for dr, dc in neighbor_dirs:
                    nr, nc = r + dr, c + dc
                    if (0 <= nr < ROWS and 0 <= nc < COLS and 
                        grid[nr][nc] == 0 and (nr, nc) not in visit):
                        queue.append((nr, nc))
                        visit.add((nr, nc))
            length += 1
        
        return -1