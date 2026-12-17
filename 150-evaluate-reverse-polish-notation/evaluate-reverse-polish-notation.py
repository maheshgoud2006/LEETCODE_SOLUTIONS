class Solution(object):
    def evalRPN(self, tokens):
        stack = []

        for i in tokens:

            if i == "+":
                stack.append(stack.pop() + stack.pop())

            elif i == "*":
                stack.append(stack.pop() * stack.pop())

            elif i == "-":
                s = stack.pop()
                f = stack.pop()
                stack.append(f - s)

            elif i == "/":
                s = stack.pop()
                f = stack.pop()
                stack.append(int(f / s))

            else:
                stack.append(int(i))

        return stack[-1]