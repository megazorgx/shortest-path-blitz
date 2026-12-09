# Shortest Path Blitz

Fast exact shortest-path solver in pure Python for directed graphs with up to
25,000 nodes, 60,000 edges, 50,000 queries, and weights from 0 to 10^12
(answers can exceed 2^53 and stay exact integers).

## Approach

- Queries are **grouped by source**, so one Dijkstra run answers every query
  sharing a start node
- Each run **stops early** once all distinct targets for that source are settled
- Source = target answered 0 immediately; no-edges graphs short-circuited
- Fast integer parsing over the whole input at once

## Verification

- All public examples pass
- 60 random small graphs matched Floyd–Warshall brute force, including zero
  and 10^12 weights
- Synthetic maximum-size test (25k nodes / 60k edges / 50k queries, 3 sources):
  ~0.37s locally
