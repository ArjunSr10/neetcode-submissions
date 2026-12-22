class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for i in range(len(tokens)):
            if tokens[i] in '+-/*':
                operator = tokens[i]
                operandTwo = int(stack.pop())
                operandOne = int(stack.pop())

                if operator == "+":
                    stack.append(operandOne + operandTwo)
                elif operator == "-":
                    stack.append(operandOne - operandTwo)
                elif operator == "*":
                    stack.append(operandOne * operandTwo)
                else:
                    stack.append(operandOne / operandTwo)

            else:
                stack.append(tokens[i])

        return int(stack[-1])