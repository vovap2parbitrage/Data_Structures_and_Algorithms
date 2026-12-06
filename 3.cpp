#include <bits/stdc++.h>

class Solution {
public:
    int lengthOfLongestSubstring(std::string s) {
        int n = s.size();
        int result = 0;
        int i = 0;
        int j = 0;
        std::unordered_map<char, int> sw;
        while(j < n) {
            sw[s[j]]++;
            while(sw[s[j]] == 2) {
                sw[s[i]]--;
                i++;
            }
            int size = j - i + 1;
            if(result < size) {
                result = size;
            }

            j++;
        }

        return result;
    }
};

int main() {
    Solution s;
    std::string st = "bbbbbbbbb";
    std::cout << s.lengthOfLongestSubstring(st) << "\n";

    return 0;
}