#include <bits/stdc++.h>

#define inf 1e18

class Solution {
public:
    int networkDelayTime(std::vector<std::vector<int>>& times, int n, int k) {
        std::vector<std::vector<std::pair<int, int>>> adj(n + 1);
        for(const auto& el : times) {
            adj[el[0]].push_back({el[2], el[1]});
        }

        std::vector<long long> dist(n + 1, inf);
        dist[k] = 0;
        using P = std::pair<long long, int>;
        std::priority_queue<P, std::vector<P>, std::greater<P>> pq;

        pq.push({0, k});

        while(!pq.empty()) {
            long long d = pq.top().first;
            int u = pq.top().second;
            pq.pop();

            for(const auto& el : adj[u]) {
                int w = el.first, v = el.second;
                if(dist[v] > d + w) {
                    dist[v] = d + w;
                    pq.push({dist[v], v});
                }
            }
        }

        long long maxim = *std::max_element(dist.begin() + 1, dist.end());
        if(maxim == inf) return -1;
        return maxim;
    }
};

int main() {
    std::vector<std::vector<int>> times = {{1, 2, 1}};
    int n = 2;
    int k = 2;
    Solution s;
    std::cout << s.networkDelayTime(times, n, k);
    return 0;
}