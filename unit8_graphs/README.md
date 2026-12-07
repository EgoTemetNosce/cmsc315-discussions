# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

## Completed Implementation

I completed every TODO block and preserved the starter's comments and prompts. I retained the three placeholder output prompts as comments and replaced their runtime output with the completed graph, traversal, and edge-case results.

| Assignment requirement | What I implemented and verified |
| --- | --- |
| Graph structure | I created an adjacency list using a dictionary whose keys named streaming users and whose lists named neighboring users. The initial graph contained six users and multiple connections, including a cycle. |
| Undirected relationships | I recorded each connection in both users' neighbor lists because shared viewing preferences were modeled as mutual relationships. |
| BFS | I used `deque`, removed nodes from the front with `popleft()`, and appended newly discovered neighbors at the back. |
| Queue explanation | I placed new neighbors behind nodes already waiting, so all nodes in a nearer distance level were processed before more distant nodes. |
| Visited set | I marked a node as visited when I queued it. This prevented repeated discoveries from cycles, duplicate neighbor entries, or self-loops. |
| Main demonstration | I displayed the adjacency list and printed each processed node, newly queued neighbors, remaining queue, and final traversal order. |
| Added node and edge | I added Gray and both directions of a Devon-Gray connection, then displayed and traversed the updated graph. |
| Edge cases | I checked a different starting node, a disconnected graph, an isolated start, a missing start, a single-node graph, an empty graph, and cycles with repeated connections. |
| Input preservation | I copied the adjacency lists before traversal and verified that BFS did not change them. |

## Execution

I ran the completed program with Python 3 using only the standard library. I documented the following command for running it from the repository root:

```bash
python unit8_graphs/unit8_discussion.py
```

From inside `unit8_graphs`, the equivalent command was:

```bash
python unit8_discussion.py
```

I enabled the detailed trace with `bfs(graph, start, trace=True)`. Calls with only `graph` and `start` returned the traversal list without printing trace messages. The graph used hashable user names and adjacency lists; list order determined the order of users within a BFS level.

## Observed Traversal Results

| Scenario | Starting node | Observed traversal |
| --- | --- | --- |
| Initial graph | Alex | Alex, Blair, Casey, Devon, Emery, Finley |
| Added Gray and Devon-Gray connection | Alex | Alex, Blair, Casey, Devon, Emery, Finley, Gray |
| Different starting node | Finley | Finley, Casey, Emery, Alex, Blair, Devon, Gray |
| Disconnected graph with Solo | Alex | Alex, Blair, Casey, Devon, Emery, Finley, Gray; Solo was not reached |
| Isolated starting node | Solo | Solo |
| Missing starting node | Unknown | `[]` |
| Single-node graph | OnlyUser | OnlyUser |
| Empty graph | Alex | `[]` |
| Cycles, duplicate neighbors, and self-loop | A | A, B, C; each node was visited once |

Alex occupied level 0. Blair and Casey occupied level 1. Devon, Emery, and Finley occupied level 2. After the graph changed, Gray occupied level 3. A traversal stayed inside the starting node's connected component, so it did not automatically visit disconnected users. Both the initial and updated traversal assertions passed, all seven edge-case checks passed, and the graph-preservation assertion passed.

## Complexity and BFS Compared with DFS

For the component reached from the start, the traversal took `O(V + E)` time under the usual average constant-time set-membership assumption. It processed each reached vertex once and examined its adjacency entries once. An undirected edge appeared in two lists; that constant factor did not change the bound. The queue, visited set, and returned order required `O(V)` auxiliary space. Optional printing added the cost of formatting and displaying queue snapshots, so the detailed trace was intended for this small demonstration.

| Concept | BFS | DFS, compared conceptually |
| --- | --- | --- |
| Main mechanism | Used a FIFO queue. | Used a stack or recursion. |
| Exploration order | Completed nearer distance levels before deeper levels. | Followed one branch deeply before backtracking. |
| Useful preference | Suited exploring close connections or finding minimum edge-count distances in an unweighted graph. | Suited branch exploration, maze backtracking, or investigating longer chains of related items. |
| Storage consideration | Could hold a broad frontier of waiting nodes. | Could hold a deep stack; recursive versions could reach the recursion limit. Both approaches could still require `O(V)` space with visited tracking. |

I implemented BFS as required by the supplied starter and implementation rubric, and I compared it with DFS conceptually. In the streaming example, BFS organized similar users by connection distance. A real recommender would also have needed viewing-history data and a ranking method to turn those connections into movie recommendations. Neither traversal alone measured popularity or ratings.

## Completed Reflection

I learned how adjacency lists represented relationships between users and how a queue controlled breadth-first traversal. I modeled six streaming users, added a seventh user, and used Python's deque to process neighbors in first-in, first-out order. This helped me see why all users one connection away were visited before users two connections away.

My main challenge was preventing repeated visits when different paths reached the same user. I handled this by marking each user as visited when I added that user to the queue. I also checked empty graphs and missing starts before traversal and tested disconnected components, an isolated user, duplicate neighbors, a self-loop, and a different starting user.

Compared with BFS, DFS followed one branch deeply before backtracking and used a stack or recursion. I preferred BFS for identifying nearby users whose viewing choices could inform recommendations because connection distance mattered. DFS would have suited exploring longer chains of related genres for niche content. BFS did not automatically identify popular movies; a real recommendation system would also have needed viewing histories, ratings, or a separate ranking method.

## Submission Checklist Review

I reviewed `submission_checklist.md` along with the Unit 8 rubric. I verified the code-modification, edge-case, concept-understanding, and customization requirements against the completed program and this README. The original TODO prompts remained present. The starter and completed programs were both executed, and the completed version's functional assertions passed.

GitHub commits/uploads, the LEO initial post, and two peer replies remained unverified at preparation time. The initial post was drafted separately. Peer replies required the classmates' actual posts so that their implementation choices and edge cases could be compared accurately.

## Actual Console Output

I captured the following console output from the completed program.

```text
=== UNIT 8: BREADTH-FIRST SEARCH ===

=== GRAPH STRUCTURE ===
Nodes were streaming users; edges linked shared viewing preferences.
Alex: ['Blair', 'Casey']
Blair: ['Alex', 'Devon', 'Emery']
Casey: ['Alex', 'Finley']
Devon: ['Blair']
Emery: ['Blair', 'Finley']
Finley: ['Casey', 'Emery']

=== BFS TRAVERSAL ===
Start: Alex
Initial queue (front to back): ['Alex']
Step 1: visited Alex; added ['Blair', 'Casey']; queue (front to back): ['Blair', 'Casey']
Step 2: visited Blair; added ['Devon', 'Emery']; queue (front to back): ['Casey', 'Devon', 'Emery']
Step 3: visited Casey; added ['Finley']; queue (front to back): ['Devon', 'Emery', 'Finley']
Step 4: visited Devon; added []; queue (front to back): ['Emery', 'Finley']
Step 5: visited Emery; added []; queue (front to back): ['Finley']
Step 6: visited Finley; added []; queue (front to back): []
Traversal order: Alex, Blair, Casey, Devon, Emery, Finley
Level 0: Alex; level 1: Blair, Casey; level 2: Devon, Emery, Finley.
Blair and Casey were processed before any user two edges from Alex.

=== UPDATED GRAPH: ADDED GRAY AND THE DEVON-GRAY EDGE ===
Alex: ['Blair', 'Casey']
Blair: ['Alex', 'Devon', 'Emery']
Casey: ['Alex', 'Finley']
Devon: ['Blair', 'Gray']
Emery: ['Blair', 'Finley']
Finley: ['Casey', 'Emery']
Gray: ['Devon']
Start: Alex
Initial queue (front to back): ['Alex']
Step 1: visited Alex; added ['Blair', 'Casey']; queue (front to back): ['Blair', 'Casey']
Step 2: visited Blair; added ['Devon', 'Emery']; queue (front to back): ['Casey', 'Devon', 'Emery']
Step 3: visited Casey; added ['Finley']; queue (front to back): ['Devon', 'Emery', 'Finley']
Step 4: visited Devon; added ['Gray']; queue (front to back): ['Emery', 'Finley', 'Gray']
Step 5: visited Emery; added []; queue (front to back): ['Finley', 'Gray']
Step 6: visited Finley; added []; queue (front to back): ['Gray']
Step 7: visited Gray; added []; queue (front to back): []
Updated traversal order: Alex, Blair, Casey, Devon, Emery, Finley, Gray
Gray was reached at level 3 through Alex, Blair, Devon, Gray.
BFS found connection levels; it did not rank movies by popularity or ratings.

=== EDGE CASE TESTS ===

Different starting node | start='Finley' | order=['Finley', 'Casey', 'Emery', 'Alex', 'Blair', 'Devon', 'Gray'] | PASS
Casey and Emery were Finley's direct neighbors, so both came before Alex.

Disconnected graph | start='Alex' | order=['Alex', 'Blair', 'Casey', 'Devon', 'Emery', 'Finley', 'Gray'] | PASS
Solo was omitted because no path connected Alex to that isolated user.

Isolated starting node | start='Solo' | order=['Solo'] | PASS
Solo was valid, but its empty neighbor list ended the traversal immediately.

Missing starting node | start='Unknown' | order=[] | PASS
Unknown was not a graph key, so BFS safely returned an empty list.

Single-node graph | start='OnlyUser' | order=['OnlyUser'] | PASS
The only node was visited once even though there were no edges.

Empty graph | start='Alex' | order=[] | PASS
There were no nodes to visit, so BFS returned an empty list.

Cycles, duplicate neighbors, and a self-loop | start='A' | order=['A', 'B', 'C'] | PASS
Each node was queued once; repeated connections did not repeat visits.

All assertions passed: initial and updated traversals, input preservation, and 7 edge cases.
```
