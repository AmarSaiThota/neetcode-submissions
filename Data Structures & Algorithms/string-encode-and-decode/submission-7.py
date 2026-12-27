class Solution:

    def encode(self, strs: List[str]) -> str:
        strs2 = ""
        for s in strs:
            strs2 += s
            strs2 += "Ó"
        return strs2

    def decode(self, s: str) -> List[str]:
        arr = []
        word = ""
        for char in s:
            if char != "Ó":
                word += char
            else:
                arr.append(word)
                word = ""

        return arr





         
