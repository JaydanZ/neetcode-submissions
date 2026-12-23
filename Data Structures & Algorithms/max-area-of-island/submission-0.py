class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # similar to num of islands problem
        # given a 2d grid
        # 1 is land, 0 is water
        # island is defined as a group of 1's connected horizontally or vertically
        # You may assume all four edges of the grid are surrounded by water
        # the area of an island is defined as the number of cells within the island
        # return the maximum area of an island in grid, if no island exists return 0

        # observations
        # graph problem
        # 1 and 0 are integers
        # similar to num of islands, we just need to calculate the area of the island when we are checking if there are other connect land masses
        # thinking we can utilize dfs, when we are checking for connected land masses and increasing our area count
        # once we have seen a land, set it's value to 0, marking we've already seen it before
        # once dfs is completed, we will check our return area and see if its greater than our current max
        # return max


        def dfs(row, column):
            if row < 0 or row > len(grid) - 1 or column < 0 or column > len(grid[row]) - 1 or grid[row][column] == 0:
                return 0
            
            grid[row][column] = 0

            # UP DOWN LEFT RIGHT

            return 1 + dfs(row - 1, column) + dfs(row + 1, column) + dfs(row, column - 1) + dfs(row, column + 1)

        maxArea = 0

        for row in range(len(grid)):
            for column in range(len(grid[row])):
                if grid[row][column] == 1:
                    # found land
                    areaOfLand = dfs(row,column)
                    maxArea = max(maxArea, areaOfLand)

        return maxArea

        