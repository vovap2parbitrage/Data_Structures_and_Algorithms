class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        result = 0
        suma = 0
        odd_counter = 0
        even_counter = 1
        for i in range(len(arr)):
            if (suma + arr[i]) % 2 == 0:
                even_counter += 1
                result += odd_counter
                suma += arr[i]
            else:
                odd_counter += 1
                result += even_counter
                suma += arr[i]
        return result % (10**9 + 7)


arr = [1,3,5]
print(Solution().numOfSubarrays(arr))