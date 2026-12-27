class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        for token in tokens:
            if token in ("+", "-", "*", "/"):
                b = stack.pop()  # second operand (popped first)
                a = stack.pop()  # first operand
                
                if token == "+":
                    result = a + b

                elif token == "-":
                    result = a - b

                elif token == "*":
                    result = a * b

                else:
                    result = int(a / b)

                stack.append(result)
            else:
                stack.append(int(token))

        return stack.pop()
        
        