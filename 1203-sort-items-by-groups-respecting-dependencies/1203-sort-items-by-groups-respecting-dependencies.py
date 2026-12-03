class Solution:
    def sortItems(self, n, m, group, beforeItems):
        from collections import deque, defaultdict

        group = group[:]

        # Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs
        group_graph = [[] for _ in range(m)]
        item_graph = [[] for _ in range(n)]

        group_indegree = [0] * m
        item_indegree = [0] * n

        for i in range(n):
            for prev in beforeItems[i]:
                if group[prev] == group[i]:
                    item_graph[prev].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sorting
        def topo_sort(graph, indegree):
            q = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    q.append(i)

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            if len(result) != len(graph):
                return []

            return result

        # Sort groups
        sorted_groups = topo_sort(group_graph, group_indegree)

        if not sorted_groups:
            return []

        # Sort items
        sorted_items = topo_sort(item_graph, item_indegree)

        if not sorted_items:
            return []

        # Organize items by group
        group_items = defaultdict(list)

        for item in sorted_items:
            group_items[group[item]].append(item)

        # Build final answer
        answer = []

        for g in sorted_groups:
            answer.extend(group_items[g])

        return answer