"""
Solve for the coordinates of X in input.txt.

Rules:
  NAME is at x,y                 -> NAME = (x, y)
  NAME is +dx,+dy from OTHER     -> NAME = OTHER + (dx, dy)
  NAME is between A and B        -> NAME = (A + B) / 2

We use Z3 over real numbers because some intermediate points
end up with half-integer coordinates.
"""

import collections
import re

from z3 import Real, Solver, sat

# Read all clue lines from the input file.
lines = open("input.txt").read().splitlines()

# Regex for "NAME is at x,y".
abs_re = re.compile(r"^(\w+) is at (-?\d+),(-?\d+)$")

# Regex for "NAME is between A and B".
mid_re = re.compile(r"^(\w+) is between (\w+) and (\w+)$")

# Regex for "NAME is +dx,+dy from OTHER".
rel_re = re.compile(r"^(\w+) is ([+-]\d+),([+-]\d+) from (\w+)$")

# Anchors are entities with known absolute coordinates.
anchors = {}

# Midpoint clues are stored as (NAME, A, B).
mids = []

# Relative clues are stored as (NAME, dx, dy, OTHER).
rels = []

# Parse every line into one of the three clue types.
for s in lines:
    # Remove leading/trailing whitespace.
    s = s.strip()

    # Try the absolute-coordinate pattern first.
    if m := abs_re.match(s):
        a, x, y = m.groups()
        anchors[a] = (int(x), int(y))

    # Then try the midpoint pattern.
    elif m := mid_re.match(s):
        mids.append(m.groups())

    # Then try the relative-offset pattern.
    elif m := rel_re.match(s):
        a, dx, dy, b = m.groups()
        rels.append((a, int(dx), int(dy), b))

# Build an undirected adjacency graph of all entities mentioned in clues.
adj = collections.defaultdict(set)

# A midpoint clue connects the midpoint entity to both endpoints.
for a, b, c in mids:
    adj[a].update([b, c])
    adj[b].update([a, c])
    adj[c].update([a, b])

# A relative clue connects the two entities involved.
for a, dx, dy, b in rels:
    adj[a].add(b)
    adj[b].add(a)

# Find the connected component that contains X.
seen = {"X"}
q = collections.deque(["X"])

# Breadth-first search over the entity graph.
while q:
    u = q.popleft()
    for v in adj[u]:
        if v not in seen:
            seen.add(v)
            q.append(v)

# Create one real-valued x variable and one real-valued y variable per entity.
Xv = {n: Real("x_" + n) for n in seen}
Yv = {n: Real("y_" + n) for n in seen}

# Create the Z3 solver.
s = Solver()

# Add midpoint equations: 2*A = B + C for both coordinates.
for a, b, c in mids:
    if a in seen:
        s.add(2 * Xv[a] == Xv[b] + Xv[c],
              2 * Yv[a] == Yv[b] + Yv[c])

# Add relative-offset equations: A = B + (dx, dy).
for a, dx, dy, b in rels:
    if a in seen:
        s.add(Xv[a] == Xv[b] + dx,
              Yv[a] == Yv[b] + dy)

# Add absolute-coordinate equations for every anchor in this component.
for a, (x, y) in anchors.items():
    if a in seen:
        s.add(Xv[a] == x, Yv[a] == y)

# Solve the system.
assert s.check() == sat

# Extract the satisfying model.
m = s.model()

# Print the coordinates of X.
print("X =", m[Xv["X"]], m[Yv["X"]])

# Build a second solver with the same constraints.
s2 = Solver()
s2.add(s.assertions())

# Require X to differ from the value we just found.
s2.add((Xv["X"] != m[Xv["X"]]) | (Yv["X"] != m[Yv["X"]]))

# If this is unsat, the solution for X is unique.
print("another solution for X?", s2.check())
