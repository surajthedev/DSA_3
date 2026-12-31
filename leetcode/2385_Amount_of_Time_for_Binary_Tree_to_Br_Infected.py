# You are given the root of a binary tree with unique values, and an integer start. At minute 0, an infection starts from the node with value start.

# Each minute, a node becomes infected if:

# The node is currently uninfected.
# The node is adjacent to an infected node.
# Return the number of minutes needed for the entire tree to be infected.



# Example 1:


# Input: root = [1,5,3,null,4,10,6,9,2], start = 3
# Output: 4
# Explanation: The following nodes are infected during:
# - Minute 0: Node 3
# - Minute 1: Nodes 1, 10 and 6
# - Minute 2: Node 5
# - Minute 3: Node 4
# - Minute 4: Nodes 9 and 2
# It takes 4 minutes for the whole tree to be infected so we return 4.
# Example 2:


# Input: root = [1], start = 1
# Output: 0
# Explanation: At minute 0, the only node in the tree is infected so we return 0.


# Constraints:

# The number of nodes in the tree is in the range [1, 105].
# 1 <= Node.val <= 105
# Each node has a unique value.
# A node with a value of start exists in the tree.
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# 1. Brute Force — O(n²)

python

class Solution:
    def amountOfTime(self, root: Optional[TreeNode], start: int) -> int:
        graph = {}

        def build(node, parent):
            if not node:
                return

            graph.setdefault(node.val, [])

            if parent:
                graph[node.val].append(parent.val)
                graph[parent.val].append(node.val)

            build(node.left, node)
            build(node.right, node)

        build(root, None)

        infected = {start}
        minutes = 0

        while len(infected) < len(graph):
            new_infected = set()

            for node in infected:
                for nei in graph[node]:
                    if nei not in infected:
                        new_infected.add(nei)

            infected.update(new_infected)
            minutes += 1

        return minutes

2. Optimal Approach — BFS + Parent Mapping — O(n)

python

class Solution:
    def amountOfTime(self, root: Optional[TreeNode], start: int) -> int:
        parent = {}
        start_node = None

        def dfs(node, par):
            nonlocal start_node

            if not node:
                return

            parent[node] = par

            if node.val == start:
                start_node = node

            dfs(node.left, node)
            dfs(node.right, node)

        dfs(root, None)

        queue = deque([start_node])
        visited = {start_node}
        minutes = -1

        while queue:
            for _ in range(len(queue)):
                node = queue.popleft()

                for nei in (node.left, node.right, parent[node]):
                    if nei and nei not in visited:
                        visited.add(nei)
                        queue.append(nei)

            minutes += 1

        return minutes
