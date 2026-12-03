#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> sortItems(int n, int m, vector<int>& group, vector<vector<int>>& beforeItems) {
        // 1. Give each ungrouped item its own unique group id.
        int gid = m;                                 // next free group id
        for (int i = 0; i < n; ++i) {
            if (group[i] == -1) group[i] = gid++;
        }
        int G = gid;                                 // total number of groups

        // 2. Build two directed graphs: items and groups.
        vector<vector<int>> itemAdj(n);
        vector<vector<int>> groupAdj(G);
        for (int cur = 0; cur < n; ++cur) {
            int curG = group[cur];
            for (int pre : beforeItems[cur]) {
                itemAdj[pre].push_back(cur);
                int preG = group[pre];
                if (preG != curG) {
                    groupAdj[preG].push_back(curG);
                }
            }
        }

        // 3. Topological order of groups and items using iterative DFS.
        vector<int> groupOrder = topoDFS(groupAdj, G);
        if (groupOrder.empty()) return {};
        vector<int> itemOrder = topoDFS(itemAdj, n);
        if (itemOrder.empty()) return {};

        // 4. Collect items belonging to each group in the item topological order.
        vector<vector<int>> itemsInGroup(G);
        for (int it : itemOrder) itemsInGroup[group[it]].push_back(it);

        // 5. Assemble final answer following the group order.
        vector<int> ans; ans.reserve(n);
        for (int g : groupOrder) {
            for (int it : itemsInGroup[g]) ans.push_back(it);
        }
        return ans;
    }

private:
    // Iterative DFS that returns a topological order or empty vector on cycle.
    vector<int> topoDFS(const vector<vector<int>>& adj, int N) {
        enum State { UNVISITED = 0, VISITING = 1, DONE = 2 };
        vector<char> state(N, UNVISITED);
        vector<int> order; order.reserve(N);
        for (int s = 0; s < N; ++s) {
            if (state[s] != UNVISITED) continue;
            // stack holds (node, next child index)
            vector<pair<int,int>> st; st.emplace_back(s, 0);
            while (!st.empty()) {
                int v = st.back().first;
                int &idx = st.back().second;
                if (state[v] == UNVISITED) state[v] = VISITING;
                if (idx < (int)adj[v].size()) {
                    int nb = adj[v][idx++];
                    if (state[nb] == UNVISITED) {
                        st.emplace_back(nb, 0);
                    } else if (state[nb] == VISITING) {
                        return {}; // cycle detected
                    }
                } else {
                    state[v] = DONE;
                    order.push_back(v);
                    st.pop_back();
                }
            }
        }
        reverse(order.begin(), order.end());
        return order;
    }
};