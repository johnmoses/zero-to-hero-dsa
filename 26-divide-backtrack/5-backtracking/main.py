"""
Backtracking (N-Queens) — rebuild-it-cold walkthrough.

SCENARIO:    Nine tasks must each take one of nine time slots, and the constraints say no two
             tasks may clash by slot or by either "diagonal" of a schedule grid (the N-Queens
             structure). Building every full arrangement and testing it checks 362,880 of them;
             backtracking abandons a partial arrangement the moment it breaks a constraint.
PATTERN:     Backtracking — build a solution one choice at a time; the instant a
             partial choice can't lead anywhere, undo it ("un-choose") and try the
             next. A guided DFS over the tree of choices that prunes dead branches.
WHEN TO USE: enumerate / count all valid configurations, or find one. Signal words:
             "all permutations/combinations/subsets", "place N things so that...",
             "generate every valid...". The skeleton is always choose -> recurse ->
             un-choose.

PROBLEM (N-Queens): count ways to place N queens on an N x N board so none attack
  another (no shared row, column, or diagonal).
  n=1 -> 1    n=4 -> 2    n=8 -> 92

KEY IDEA: place one queen per row. For the current row try each column; a column is
  safe if its column and both diagonals (row-col and row+col) are unused. Mark, recurse
  to the next row, then UNMARK before trying the next column — that un-choose step is
  what lets the search explore every arrangement without leftover state.
"""


def solve_n_queens(n):
    cols = [False] * n
    hills = [False] * (2 * n - 1)   # diagonals indexed by row - col (+ offset)
    dales = [False] * (2 * n - 1)   # diagonals indexed by row + col
    count = 0

    def backtrack(row):
        nonlocal count
        if row == n:                # placed a queen in every row -> a full solution
            count += 1
            return
        for col in range(n):
            if cols[col] or hills[row - col] or dales[row + col]:
                continue            # attacked: prune this branch
            cols[col] = hills[row - col] = dales[row + col] = True   # choose
            backtrack(row + 1)                                       # explore
            cols[col] = hills[row - col] = dales[row + col] = False  # un-choose

    backtrack(0)
    return count


def scenario_demo():
    """Real-world scenario: place 9 non-attacking queens (a 9-slot constraint schedule)."""
    from itertools import permutations
    n = 9

    full_boards = brute_solutions = 0                        # obvious approach: build and test every arrangement
    for cols in permutations(range(n)):
        full_boards += 1
        if len({r + c for r, c in enumerate(cols)}) == n and len({r - c for r, c in enumerate(cols)}) == n:
            brute_solutions += 1

    visited = {"count": 0}
    used_cols, hills, dales = [False] * n, [False] * (2 * n - 1), [False] * (2 * n - 1)
    solutions = 0

    def backtrack(row):
        nonlocal solutions
        if row == n:
            solutions += 1
            return
        for col in range(n):
            if used_cols[col] or hills[row - col] or dales[row + col]:
                continue                                     # pruned: this partial placement already clashes
            visited["count"] += 1
            used_cols[col] = hills[row - col] = dales[row + col] = True
            backtrack(row + 1)
            used_cols[col] = hills[row - col] = dales[row + col] = False

    backtrack(0)
    assert solve_n_queens(n) == solutions == brute_solutions == 352     # same answer
    assert full_boards > 20 * visited["count"]
    print(f"measured: solutions = {solutions} | full arrangements tested = {full_boards:,} | partial placements tried = {visited['count']:,}")
    return {"n": n, "solutions": solutions, "naive": full_boards, "pattern": visited["count"]}


if __name__ == "__main__":
    assert solve_n_queens(1) == 1    # trivial board
    assert solve_n_queens(2) == 0    # impossible
    assert solve_n_queens(3) == 0    # impossible
    assert solve_n_queens(4) == 2    # classic
    assert solve_n_queens(5) == 10
    assert solve_n_queens(8) == 92   # the famous one
    scenario_demo()
    print("Backtracking (N-Queens): all asserts passed")
