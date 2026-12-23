class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # given a 2d grid
        # 1 represents land, 0 represents water
        # count and return the number of islands (int)

        # An island is formed by connecting adjacent lands horizontally or vertically and is surrounded by water
        # You may assume water is surrounding the grid (i.e., all the edges are water)
        
        # observations
        # if there is 1 by itself in the 2d grid, that counts as an island
        # Islands cannot be formed by diagonally connecting lands (i.e. [[1,0][0,1]])
        # the 1's and 0's are represented by strings not ints
        # we can always assume the columns for each row will be equal in length
        # 1 <= grid.length, grid[i].length <= 100

        # approach
        # brute force:
        # having two loops over the array and then checking if we've come across a land we havent seen before and then increse the island seen count by 1
        # then after checking to see if there are any other connecting lands to it (horzontally or vertically) that we havent seen before

        # optimal
        # graph problem
        # start the same way as the brute force, with two loops over the 2d array
        # check if we've come across a land (i.e. 1), we do not need to check if we've seen it before cause instead of adding the land coords to a set
        # we are just going to change the value to 0, representing that we've seen it before (doing this will keep us at o(1) space)
        # after we've come across a land, then run DFS to check if there are any connected lands to it (horzontally or vertically)
        # also we need to ensure we are increasing the count at the same time we set the land to 0 after seeing it

        def dfs(row, column):
            if row < 0 or row > len(grid) - 1 or column < 0 or column > len(grid[row]) - 1 or grid[row][column] == "0":
                return

            grid[row][column] = "0"

            # UP, DOWN, LEFT, RIGHT
            dfs(row + 1, column)
            dfs(row - 1, column)
            dfs(row, column - 1)
            dfs(row, column + 1)
        
        islandCount = 0;

        for row in range(len(grid)):
            for column in range (len(grid[row])):
                if grid[row][column] == "1":
                    # land found
                    islandCount += 1
                    #grid[row][column] = "0"

                    # dfs
                    dfs(row, column)

        return islandCount