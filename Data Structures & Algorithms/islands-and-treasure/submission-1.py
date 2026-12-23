from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # given a M x N 2D grid
        # initialized with these three possible values
        # -1: A water cell that can not be traversed
        # 0: a treasure chest
        # INF: A land cell that can be traversed, represented by 2^31 - 1 = 2147483647
        # Fill each land cell with the distance to its nearest treasure chest. If a land cell cannot reach a treasure chest, then keep the land val as INF
        # Assume the grid can only be traversed up, down, left or right

        # Observations
        # we need to modify the grid in-place (meaning we need to update the land values to their distance)
        # Naive way would be to run DFS on every single land piece and find their min distance to a treasure chest, but we would be computing multiple land masses we've already calculated (too slow)
        # we can only move up down left or right
        # what if we start with calculating all positions of treasure chests?
        # then run BFS for all treasure chests
        # we can't run BFS for one treasure chest at a time, this would be too slow and we would be at the same problem again with updating land masses we've already traversed and calculated
        # what if we run BFS simultaniously for all treasure chests?
        
        # approach
        # we will utilize a queue and a set
        # first loop through the 2d array and gather the coords for each treasure chest (row, col)
        # then store the coord in the seen set and add it to our queue
        # once this is completed, we run a while loop (while queue)
        # and then a for loop inside in range of the current length of the queue, we do this so we begin BFS for all the treasure chests at the same time
        # we then pop off the coord from the queue
        # then update that value to the current distance (current iteration), this will work because at the first iteration, we are starting at the chests location and chests are represented by 0
        # then run our helper function in each direction (up, down, left, right)
        # in this function, first check if our new position is valid (not out of bounds or water) or if it already exists in the set
        # if not valid or has already been seen, just return
        # otherwise add the coord to the seen set and add the coord to the queue

        seen = set()
        queue = deque()

        def bfs(row,col):
            if row < 0 or row > len(grid) - 1 or col < 0 or col > len(grid[row]) - 1 or grid[row][col] == -1 or (row, col) in seen:
                return

            seen.add((row, col))
            queue.append((row, col))

        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == 0:
                    seen.add((row,col))
                    queue.append((row, col))

        # now run bfs simultaniously for each treasure chest
        distance = 0
        while queue:
            for i in range(len(queue)):
                row, col = queue.popleft()
                grid[row][col] = distance

                bfs(row - 1, col)
                bfs(row + 1, col)
                bfs(row, col - 1)
                bfs(row, col + 1)
            distance += 1

        # time: o(m * n)
        # space: o(m * n)
