# class Solution:
#     def digitSum(self, s: str, k: int) -> str:
#         while len(s) > k:
#             counter = 0
#             suma = 0
#             new_s = ""
#             for el in s:
#                 if (counter > 0 and counter % k == 0) or counter == len(s):
#                     new_s += str(suma)
#                     suma = int(el)
#                 else:
#                     suma += int(el)
#                 counter += 1
#                 if counter == len(s):
#                     new_s += str(suma)
#             s = new_s
#         return s


class Solution:
    def digitSum(self, s: str, k: int) -> str:
        while len(s) > k:
            chunks = []
            for i in range(0, len(s), k):
                chunks.append(s[i:i+k])
            new_s = ""
            for subarr in chunks:
                new_s += str(sum(int(el) for el in subarr))
            s = new_s
        return s


s = "00000000"
k = 3
print(Solution().digitSum(s, k))