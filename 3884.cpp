#include <bits/stdc++.h>

class Solution {
public:
    int firstMatchingIndex(std::string s) {
        int n = s.size();
        int i = 0;
        while(i <= n - i - 1) {
            if(s[i] == s[n - i - 1]) return i;
            i++;
        }

        return -1;
    }
};

int main() {
    Solution sol;
    std::string s = "abcdab";
    std::cout << sol.firstMatchingIndex(s);

    return 0;
}