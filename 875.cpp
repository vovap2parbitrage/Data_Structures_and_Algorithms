#include <bits/stdc++.h>

class Solution {
public:
    bool canEat(const std::vector<int>& piles, int h, int k) {
        long long requireHours = 0;
        for(const auto& el : piles) {
            requireHours += el / k;
            if(el % k != 0) requireHours++;
            if(requireHours > h) break;
        }

        return requireHours <= h;
    }

    int minEatingSpeed(std::vector<int>& piles, int h) {
        long long l = 1;
        long long r = *std::max_element(piles.begin(), piles.end());
        while(l < r) {
            long long mid = l + (r - l) / 2;
            if(canEat(piles, h, mid)) {
                r = mid;
            }
            else {
                l = mid + 1;
            }
        }

        return r;
    }
};

int main() {
    Solution s;
    std::vector<int> piles = {30, 11, 23, 4, 20};
    int h = 6;
    std::cout << s.minEatingSpeed(piles, h) << " ";
    return 0;
}
