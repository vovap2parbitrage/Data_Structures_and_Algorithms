#include <bits/stdc++.h>

class Solution {
public:
    static int search(std::vector<int>& nums, int target) {
        int result = -1;
        int l = 0;
        int r = (int)nums.size() - 1;
        while(l < r) {
            int mid = l + (r - l) / 2;
            if(target <= nums[mid]) {
                r = mid;
            }
            else {
                l = mid + 1;
            }
        }

        if(nums[r] != target) return -1;
        return r;
    }
};

int main() {
    std::vector<int> nums = {-1, 0, 3, 5, 9, 12};
    int target = 9;
    std::cout << Solution::search(nums, target);
    return 0;
}