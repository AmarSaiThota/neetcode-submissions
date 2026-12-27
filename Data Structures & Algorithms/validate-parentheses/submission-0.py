class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "]": "[", "}": "{"}

        stack = []

        for char in s:
            if char in pairs:
                if not stack:
                    return False
                if stack[-1] != pairs[char]:
                    return False
                stack.pop()
            else:
                stack.append(char)

        if stack:
            return False
        else:
            return True

        
        