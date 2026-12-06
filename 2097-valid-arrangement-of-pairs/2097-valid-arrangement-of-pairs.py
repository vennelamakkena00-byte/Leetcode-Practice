class Solution:
    def validArrangement(self, pairs):
        from collections import defaultdict

        graph = defaultdict(list)
        degree = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        start = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start = node
                break

        stack = [start]
        result = []

        while stack:
            node = stack[-1]

            if graph[node]:
                stack.append(graph[node].pop())
            else:
                result.append(stack.pop())

        result.reverse()

        return [[result[i], result[i + 1]]
                for i in range(len(result) - 1)]