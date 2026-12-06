class Solution:
    def romanToInt(self, s: str) -> int:
        suma = 0
        symbs = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }
        i = 0
        while i < len(s):
            curr = symbs[s[i]]
            next = 0 if i + 1 >= len(s) else symbs[s[i+1]]
            if curr < next:
                suma += next - curr
                i += 2
            else:
                suma += curr
                i += 1
        return suma

s = "CCLIII"
print(Solution().romanToInt(s))