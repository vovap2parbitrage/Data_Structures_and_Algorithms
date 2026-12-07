#include <bits/stdc++.h>

class Solution {
public:

    int climbStairs(int n) {
        std::vector<int> mem(n + 1, -1);
        mem[0] = 1;
        mem[1] = 1;

        for(int i = 2; i < n + 1; i++) {
            mem[i] = mem[i - 1] + mem[i - 2];
        }

        return mem[n];
    }
};

int main() {
    Solution s;
    int n = 4;
    std::cout << s.climbStairs(n);
    return 0;
}