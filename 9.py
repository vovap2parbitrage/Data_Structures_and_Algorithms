class Solution:
    def isPalindrome(self, x: int) -> bool:
        x_orig = x
        check_x = 0
        while x > 0:
            check_x *= 10
            check_x += x % 10
            x = int(x / 10)

        return x_orig == check_x

print(Solution().isPalindrome(121))