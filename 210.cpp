#include <bits/stdc++.h>

// class Solution {
// public:
//     bool dfs(int node, std::vector<std::vector<int>>& adj, std::vector<int>& state) {
//         state[node] = 1;

//         for(const auto& el : adj[node]) {
//             if(state[el] == 1) return false;
//             if(state[el] == 0) dfs(el, adj, state);
//         }

//         topo.push_back(node);
//         state[node] = 2;
//         return true;
//     }

//     std::vector<int> findOrder(int numCourses, std::vector<std::vector<int>>& prerequisites) {
//         std::vector<std::vector<int>> adj(numCourses);
//         for(const auto& el : prerequisites) {
//             adj[el[0]].push_back(el[1]);
//         }

//         std::vector<int> state(numCourses, 0);

//         for(int i = 0; i < numCourses; i++) {
//             if(state[i] == 0)
//                 if(!dfs(i, adj, state)) return {};
//         }

//         if((int)topo.size() == numCourses) return topo;
//         return {};
//     }

// private:
//     std::vector<int> topo;
// };

class Solution {
public:
    std::vector<int> findOrder(int numCourses, std::vector<std::vector<int>>& prerequisites) {
        std::vector<int> topo;
        std::vector<std::vector<int>> adj(numCourses);
        std::vector<int> indeg(numCourses, 0);
        for(const auto& el : prerequisites) {
            adj[el[1]].push_back(el[0]);
            indeg[el[0]]++;
        }

        std::queue<int> q;
        for(int i = 0; i < numCourses; i++)
            if(indeg[i] == 0) q.push(i);
        
        while(!q.empty()) {
            int u = q.front();
            q.pop();

            for(const auto& v : adj[u]) {
                indeg[v]--;
                if(indeg[v] == 0) q.push(v);
            }
            
            topo.push_back(u);
        }

        if((int)topo.size() == numCourses) return topo;
        return {};
    }
};

int main() {
    auto s = Solution();
    int nC = 4;
    std::vector<std::vector<int>> prer = {{0, 1}, {0, 2}, {1, 3}, {2, 3}};
    auto result = s.findOrder(nC, prer);
    for(const auto& el : result) {
        std::cout << el << " ";
    }

    return 0;
}