"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start, trace=False):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.

    Return an empty list for an empty graph or a missing starting node.
    Print each queue update only when trace=True, so the function can
    also be reused without producing console output.
    """

    # An empty adjacency list contains no nodes that can be traversed.
    if not graph:
        if trace:
            print("No traversal: the graph was empty.")
        return []

    # Reject a missing start before accessing any adjacency lists.
    if start not in graph:
        if trace:
            print(f"No traversal: {start!r} was not in the graph.")
        return []

    # The FIFO queue processes earlier discoveries before later ones.
    # deque.popleft() removes from the front without shifting a Python list.
    queue = deque([start])

    # Here, visited means discovered: mark a node as soon as it is queued.
    # This prevents duplicate queue entries when edges form a cycle.
    visited = {start}
    order = []

    if trace:
        print(f"Start: {start}")
        print(f"Initial queue (front to back): {list(queue)}")

    # Continue until every node reachable from the start has been processed.
    while queue:
        current = queue.popleft()
        order.append(current)
        added = []

        # Add newly discovered neighbors to the BACK of the queue, behind
        # nodes already waiting. This preserves level-by-level exploration.
        # DFS instead follows a branch deeply using a stack or recursion.
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                added.append(neighbor)

        # Show exactly which neighbors were added and what waits next.
        if trace:
            print(
                f"Step {len(order)}: visited {current}; "
                f"added {added}; queue (front to back): {list(queue)}"
            )

    # Return processing order; the input graph was never changed by BFS.
    return order


def display_graph(graph):
    """Display each node and its adjacency list in insertion order."""
    for node, neighbors in graph.items():
        print(f"{node}: {neighbors}")


def check_case(label, graph, start, expected, explanation):
    """Verify one edge case and explain the observed traversal."""
    actual = bfs(graph, start)
    assert actual == expected, (
        f"{label}: expected {expected}, but received {actual}"
    )
    print(f"\n{label} | start={start!r} | order={actual} | PASS")
    print(explanation)


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    # Nodes represent streaming users; an edge represents shared viewing
    # preferences. Each undirected edge appeared in both users' lists.
    # Lists preserve neighbor order, making the demonstration repeatable.
    graph = {
        "Alex": ["Blair", "Casey"],
        "Blair": ["Alex", "Devon", "Emery"],
        "Casey": ["Alex", "Finley"],
        "Devon": ["Blair"],
        "Emery": ["Blair", "Finley"],
        "Finley": ["Casey", "Emery"],
    }

    print("\n=== GRAPH STRUCTURE ===")
    # print("TODO: Create and display a graph.")
    print("Nodes were streaming users; edges linked shared viewing preferences.")
    display_graph(graph)

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    # print("TODO: Perform and explain BFS traversal.")
    start = "Alex"
    initial_order = bfs(graph, start, trace=True)
    expected_initial = ["Alex", "Blair", "Casey", "Devon", "Emery", "Finley"]
    assert initial_order == expected_initial
    print("Traversal order:", ", ".join(initial_order))
    print("Level 0: Alex; level 1: Blair, Casey; level 2: Devon, Emery, Finley.")
    print("Blair and Casey were processed before any user two edges from Alex.")

    # Add a seventh user and both directions of the new Devon-Gray edge.
    # Gray was three edges from Alex, so it belonged after level 2.
    graph["Gray"] = ["Devon"]
    graph["Devon"].append("Gray")
    print("\n=== UPDATED GRAPH: ADDED GRAY AND THE DEVON-GRAY EDGE ===")
    display_graph(graph)

    # Copy the adjacency lists to verify that traversal did not mutate them.
    graph_before_search = {node: neighbors.copy() for node, neighbors in graph.items()}
    updated_order = bfs(graph, start, trace=True)
    expected_updated = expected_initial + ["Gray"]
    assert updated_order == expected_updated
    assert graph == graph_before_search
    print("Updated traversal order:", ", ".join(updated_order))
    print("Gray was reached at level 3 through Alex, Blair, Devon, Gray.")
    print("BFS found connection levels; it did not rank movies by popularity or ratings.")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    # print("TODO: Demonstrate and explain edge cases.")

    # A different starting user changed the levels and visitation order.
    check_case(
        "Different starting node", graph, "Finley",
        ["Finley", "Casey", "Emery", "Alex", "Blair", "Devon", "Gray"],
        "Casey and Emery were Finley's direct neighbors, so both came before Alex.",
    )

    # Copy the graph before adding an isolated user to keep examples separate.
    disconnected = {node: neighbors.copy() for node, neighbors in graph.items()}
    disconnected["Solo"] = []
    check_case(
        "Disconnected graph", disconnected, "Alex", expected_updated,
        "Solo was omitted because no path connected Alex to that isolated user.",
    )

    # Starting inside the isolated component reached only that one user.
    check_case(
        "Isolated starting node", disconnected, "Solo", ["Solo"],
        "Solo was valid, but its empty neighbor list ended the traversal immediately.",
    )

    # Missing starts were rejected rather than causing a KeyError.
    check_case(
        "Missing starting node", graph, "Unknown", [],
        "Unknown was not a graph key, so BFS safely returned an empty list.",
    )

    # A graph with one valid node still included its starting node.
    check_case(
        "Single-node graph", {"OnlyUser": []}, "OnlyUser", ["OnlyUser"],
        "The only node was visited once even though there were no edges.",
    )

    # Empty input produced no visits and did not raise an exception.
    check_case(
        "Empty graph", {}, "Alex", [],
        "There were no nodes to visit, so BFS returned an empty list.",
    )

    # Cycles, a duplicate neighbor, and a self-loop tested the visited set.
    cyclic = {
        "A": ["B", "B", "C", "A"],
        "B": ["A", "C"],
        "C": ["A", "B"],
    }
    check_case(
        "Cycles, duplicate neighbors, and a self-loop", cyclic, "A", ["A", "B", "C"],
        "Each node was queued once; repeated connections did not repeat visits.",
    )

    print("\nAll assertions passed: initial and updated traversals, input preservation, and 7 edge cases.")


if __name__ == "__main__":
    main()
