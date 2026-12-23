from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # You are given a 2-D matrix grid. Each cell can have one of three possible values:
        # 0 representing an empty cell
        # 1 representing a fresh fruit
        # 2 representing a rotten fruit
        # Every minute, if a fresh fruit is horizontally or vertically adjacent to a rotten fruit, then the fresh fruit also becomes rotten
        # Return the minimum number of minutes that must elapse until there are zero fresh fruits remaining
        # If this state is impossible within the grid, return -1
        # 1 <= grid.length, grid[i].length <= 10

        # observations
        # in this context, what does a minute mean?
        # at every iteration, compute which fresh fruit if any turn into a rotten fruit.
        # if all fresh fruit have been converted, return the amount of minutes it took
        # if there are no fresh fruit adjacent to a rotten fruit, then fresh fruit cannot turn into a rotten fruit (we would return -1)
        
        # approach
        # loop through the 2d array and gather all the coordinates of each rotten fruit (row, col) and store them in a set
        # we will also need to use a queue since we will be doing BFS. So we also need to store the coords of each rotten fruit in the queue
        # we can also increment a count of how many fresh fruit exist (used for later)
        # if there are no rotten fruit in the queue, return -1
        # then we will run a while loop, and simultaniously run BFS horizontally and vertically for each rotten fruit
        # to keep track of the minutes, we will have a minute value started at 0 and increment everytime we finish our loop
        # in our loop, we will pop from the queue, then run our BFS function
        # in our BFS function, we first need to verify our position, making sure its not out of bounds and if we've seen this rotten fruit before
        # if the position is valid and if there is a fresh fruit adjacent to us (meaning the coord we are at is a fresh fruit), we need to set it's value to 2 and store it's coords in the queue
        # if there are rotten fruit and still fresh fruit in the 2d array, we need to return -1 but how are we checking for this?
        # everytime we turn a fresh fruit into a rotten fruit, decrement our fresh fruit counter
        # if the count is still above 0 when there are no more coords in the queue, we return -1, otherwise return our minute count

        queue = deque()
        freshFruitCount = 0

        def bfs(row, col):
            if row < 0 or row > len(grid) - 1 or col < 0 or col > len(grid[row]) - 1:
                return 0
            
            nonlocal freshFruitCount

            if grid[row][col] == 1:
                grid[row][col] = 2
                queue.append((row, col))
                freshFruitCount -= 1
            else:
                return 0

        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == 2:
                    queue.append((row,col))
                elif grid[row][col] == 1:
                    freshFruitCount += 1

        # now we run BFS simultaniously for each rotten fruit
        minutes = 0
        while queue and freshFruitCount > 0:
            for i in range(len(queue)):
                row, col = queue.popleft()
                bfs(row - 1, col)
                bfs(row + 1, col)
                bfs(row, col - 1)
                bfs(row, col + 1)
            minutes += 1

        if freshFruitCount > 0:
            return -1
        else:
            return minutes

        # time: o(m * n)
        # space: o(m * n)

