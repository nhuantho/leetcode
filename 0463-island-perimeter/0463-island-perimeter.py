class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        self.m = len(grid)
        self.n = len(grid[0])
        self.res = 0

        for i in range(self.m):
            for j in range(self.n):
                if grid[i][j] == 1:
                    self.res += 4
                    if i > 0 and grid[i - 1][j] == 1:
                        self.res -= 2
                    if j > 0 and grid[i][j - 1] == 1:
                        self.res -= 2

        return self.res        