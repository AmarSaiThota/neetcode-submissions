class Solution:
    def isPalindrome(self, s: str) -> bool:

        stripped_s = []

        for char in s:
            if char.isalpha() or char.isdigit():
                stripped_s += char.lower()


        l = 0
        r = len(stripped_s) - 1

        while l < r:
            if stripped_s[l] != stripped_s[r]:
                return False
            else:
                l += 1
                r -= 1
        return True

            


            