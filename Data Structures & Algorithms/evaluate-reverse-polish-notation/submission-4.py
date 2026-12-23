class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # we need to support these operations: + - * /
        # its in reverse polish notation (i.e. 3 + 1 = 3 1 +)
        # integers can be between -200 and 200
        # maybe we could use a stack?
        # push numbers onto stack, pop once we see a operation
        # if not operation, push value onto stack
        # if operation, pop value off stack
        # if there are multiple values in the stack, we need to run a while loop to pop all of them off and run their associated operation

        stack = []

        for token in tokens:
            if token == "+":
                stack.append(stack.pop() + stack.pop())
            elif token == "-":
                val1, val2 = stack.pop(), stack.pop()
                stack.append(val2 - val1)
            elif token == "*":
                stack.append(stack.pop() * stack.pop())
            elif token == "/":
                val1, val2 = stack.pop(), stack.pop()
                stack.append(int(float(val2) / val1))
            else:
                stack.append(int(token))

        return stack.pop()

