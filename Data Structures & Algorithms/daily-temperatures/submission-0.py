class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # given an array of integers temperatures 
        # where temperatures[i] represents the daily temperatures on the ith day
        # Return an array result where result[i] is the number of days after the ith day before a warmer temperature appears on a future day
        # If there is no day in the future where a warmer temperature will appear for the ith day, set result[i] to 0 instead

        # observations
        # since we are looking for the next greatest value for each temperature, we can use a monotonic stack
        # how it will work:
        # we will loop through the temperatures list
        # inside of that loop we will have a while loop
        # this while loop goes until the stack is empty or the current number we are at is smaller than whats at the top of the monotonic stack
        # we will be storing the indicies on the monotonic stack
        # then inside the while loop, we will pop from the stack, then set in the result array (of n length) at that indice to be current indice - stack indice
        # that will give how many days before a warmer temperature appears for that temperature
        # outside of that while loop we will just append the indice to the stack
        
        result = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                indice = stack.pop()
                result[indice] = abs(indice - i)
            stack.append(i)
        return result

        # time: o(n)
        # space: o(n)
