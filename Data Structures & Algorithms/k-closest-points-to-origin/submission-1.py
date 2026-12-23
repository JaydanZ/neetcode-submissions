import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # given an 2-D array points where points[i] = [x_i, y_i]
        # also given an integer k
        # Return the k closest points to the origin (0, 0)
        # K determines how many points we return

        # we can calculate the distance from one point to (0,0) with the euclidean distance (sqrt((x1 - x2)^2 + (y1 - y2)^2))
        # order of answer array does not matter
        # answer is guaranteed to be unique (i.e. no duplicates will appear in answer)

        # observations
        # since we want the k points that are closest to (0,0) we can use a min heap
        # when we are calculating the distance, we can store points in the min heap as a tuple (i.e (length, point))
        # so we can always have the closest point at the top of the heap
        # once we've calculated all the points, run a loop in range of K and pop k points from the min heap and store them in a result array
        # return result array
        # k will always be >= 1
        # X,Y coords in a point can be between or equal -100 and 100

        heap = []
        res = []

        n = len(points)

        for i in range(n):
            distance = math.sqrt((points[i][0] - 0)**2 + (points[i][1] - 0)**2)
            storedDistance = (distance, points[i])
            heapq.heappush(heap, storedDistance)
        
        # run a loop and pop k points from the min heap and store them in result array

        for i in range(k):
            storedPoint = heapq.heappop(heap)
            res.append(storedPoint[1])

        return res