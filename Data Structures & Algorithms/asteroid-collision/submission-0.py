class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        
        for i in asteroids:
            alive = True
            while alive and stack and stack[-1] > 0 and i < 0:
                if abs(stack[-1]) > abs(i):
                    alive = False
                elif abs(stack[-1]) == abs(i):
                    stack.pop()
                    alive = False
                else:
                    stack.pop()
                
            if alive:
                stack.append(i)

                    



        return stack
        