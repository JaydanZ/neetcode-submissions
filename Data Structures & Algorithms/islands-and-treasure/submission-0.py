from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # given a M x N grid initialized with three possible values
        # -1: A water cell that can not be traversed
        # 0: a treasure chest
        # INF: a land cell that can be traversed. We use the integer 2^31 - 1 = 2147483647 to represent INF

        # Fill each land cell with the distance to its nearest treasure chest.
        # If a land cell cannot reach a treasure chest then the value should remain INF

        # Assume the grid can only be traversed up, down, left, or right
        # Modify the grid in-place

        # observations
        # we can only move UP, DOWN, LEFT, RIGHT
        # we can modify the grid in place
        # we must fill each land cell with the distance to its nearest treasure chest
        # how do we calculate the distance? 
        # its how many moves do you need to take to reach its closest treasure chest
        # we need to keep track of how many vertical / horizontal movements it takes to reach a chest for a specific piece of land
        # if we ever hit water when traversing in a direction, that direction is no longer valid and we must find a new path
        # once we hit a treasure chest, update the inital land value to the number of steps we needed to take (this is what we will be returning from our DFS recursion)

        # approach
        # we can run BFS for every treasure chest
        # so we will first get the coords of every chest in the grid
        # every time we see a treasure chest, add it to our seen set and our queue (for BFS)
        # then we need to run a while loop and for every chest, run BFS at the same time
        # how we calculate distance:
        # initally we start it at 0 and then since we are validating each coord we check in our BFS func (checking if we've seen it before, its not water or if its a valid coord),
        # we can just increment the distance by 1 for each iteration and then the coord we pop off our queue, set its value in the grid to be the distance (since it will always be land)

        seen = set()
        q = deque()

        def BFS(row, col):
            if row < 0 or row > len(grid) - 1 or col < 0 or col > len(grid[row]) - 1 or grid[row][col] == -1 or (row, col) in seen:
                return
            seen.add((row, col))
            q.append((row, col))
        
        for row in range(len(grid)):
            for column in range(len(grid[row])):
                if grid[row][column] == 0:
                    # add treasure chest to queue
                    seen.add((row, column))
                    q.append((row, column))

        # then we need to run BFS for each treasure chest coord
        distance = 0;
        while q:
            for i in range(len(q)):
                row, col = q.popleft()
                grid[row][col] = distance
                BFS(row - 1, col)
                BFS(row + 1, col)
                BFS(row, col - 1)
                BFS(row, col + 1)
            distance += 1

        # time: o(m*n)
        # space: o(m*n)
