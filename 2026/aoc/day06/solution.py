import re
from collections import defaultdict, deque

graph = dict[int, set[int]]


def parse(s: str) -> graph:
    p = re.compile(r"(\d+)-(\d+[,\d+]*)")
    graph: defaultdict[int, set[int]] = defaultdict(set)
    for match in p.finditer(s):
        left = int(match[1])
        rights = [int(r) for r in match[2].split(",")]
        for r in rights:
            graph[left].add(r)
            graph[r].add(left)
    return graph


def distance(a: int, b: int, g: graph) -> int:
    if a == b:
        return 0
    dists = {}
    q = deque()
    q.append(a)
    dists[a] = 0
    while q:
        curr = q.popleft()
        d = dists[curr]
        for nbr in g[curr]:
            if nbr in dists:
                continue
            if nbr == b:
                return d + 1
            dists[nbr] = d + 1
            q.append(nbr)
    raise RuntimeError(f"expected to find path from {a} to {b}, found none")


def align_grid(g: graph) -> list[list[int]]:
    # Phase 1: construct first row
    # grab arbitrary corner
    row_start = next(n for (n, e) in g.items() if len(e) == 2)
    seen = {row_start}
    row = [row_start]
    grid = []
    while True:
        row_start = next(
            nbr for nbr in g[row_start] if nbr not in seen and len(g[nbr]) < 4
        )
        seen.add(row_start)
        row.append(row_start)
        # reached other corner, end of first row
        if len(g[row_start]) == 2:
            grid.append(row)
            row = []
            break

    # Phase 2: fill in rest of grid
    while len(grid) < len(grid[0]):
        prev_start = grid[-1][0]
        row_start = next(nbr for nbr in g[prev_start] if nbr not in seen)
        row = [row_start]
        seen.add(row_start)
        curr = row_start
        for idx in range(1, len(grid[0])):
            above = grid[-1][idx]
            nxt = g[curr].intersection(g[above])
            nxt = {n for n in nxt if n not in seen}
            assert len(nxt) == 1
            curr = nxt.pop()
            seen.add(curr)
            row.append(curr)
        grid.append(row)

    return grid


def part1(g: graph) -> int:
    grid = align_grid(g)
    half = len(grid) // 2
    return grid[half][half]


point = tuple[int, int]


def find(grid: list[list[int]], n: int) -> point:
    for x, row in enumerate(grid):
        for y, item in enumerate(row):
            if item == n:
                return (x, y)
    raise RuntimeError(f"failed to find item {n} in grid")


def p2_generic(
    g: graph, t1: point, t2: point, t3: point, target: int
) -> tuple[float, float]:
    # We're essentially doing a change of basis from our own coordinate system
    # defined by the grid alignment into the one given by (1,2,3) being in the
    # input positions
    # Start by finding the positions of (1,2,3) and target in our coordinate system
    grid = align_grid(g)
    a1 = find(grid, 1)
    a2 = find(grid, 2)
    a3 = find(grid, 3)
    t = find(grid, target)

    # Define a new coordinate system, A
    # Let our new origin be a1, and let vectors u and v to form the bases of A.
    # u is the vector from a1 -> a2, v is a1 -> a3. w is a1 -> target. Because
    # As long as u and v are not parallel, we can express w as a combination of
    # u and v, w = alpha*u + beta*v
    # Importantly, in any rotations/flips/translations of A, alpha and beta will
    # be the same
    origin = a1
    u = (a2[0] - origin[0], a2[1] - origin[1])
    v = (a3[0] - origin[0], a3[1] - origin[1])
    w = (t[0] - origin[0], t[1] - origin[1])

    # We can alternately express w = alpha*u + beta*v as matrix multiplication:
    # [u_x | v_x][alpha] = [w_x]
    # [u_y | v_y][beta ]   [w_y]
    # To solve for alpha and beta, we simply need to invert the 2x2 matrix,
    # which has a closed-form solution
    determinant = u[0] * v[1] - v[0] * u[1]
    assert determinant != 0
    alpha = (v[1] * w[0] - v[0] * w[1]) / determinant
    beta = (-u[1] * w[0] + u[0] * w[1]) / determinant

    # Now that we know alpha and beta, consider a new coordinate system B
    # in which (1,2,3) are in the positions input. As before, we define
    # the origin (now origin_hat) to be the position of 1. u_hat is the same as
    # u, but described in the coordinates of B. v_hat is similar.
    # Because B is a rotation/flip/translation of A, our target value will be
    # found at the same alpha/beta combination of u_hat and v_hat as before.
    origin_hat = t1
    u_hat = (t2[0] - origin_hat[0], t2[1] - origin_hat[1])
    v_hat = (t3[0] - origin_hat[0], t3[1] - origin_hat[1])
    x = alpha * u_hat[0] + beta * v_hat[0] + origin_hat[0]
    y = alpha * u_hat[1] + beta * v_hat[1] + origin_hat[1]
    return (x, y)


def part2(g: graph) -> tuple[float, float]:
    return p2_generic(g, (47, 30), (29, 59), (56, 35), 2026)
