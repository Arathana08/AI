import itertools


# 1. 8-Puzzle Problem (BFS)
def puzzle_8():
    print("=== 1. 8-Puzzle Problem (BFS) ===")
    start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

    queue = [(start, [start])]
    visited = set([start])

    while queue:
        state, path = queue.pop(0)

        if state == goal:
            for step in path:
                print(step[0:3])
                print(step[3:6])
                print(step[6:9])
                print()
            break

        zero = state.index(0)
        row = zero // 3
        col = zero % 3

        moves = []
        if row > 0: moves.append(zero - 3)  # Up
        if row < 2: moves.append(zero + 3)  # Down
        if col > 0: moves.append(zero - 1)  # Left
        if col < 2: moves.append(zero + 1)  # Right

        for m in moves:
            temp = list(state)
            temp[zero], temp[m] = temp[m], temp[zero]
            new_state = tuple(temp)

            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, path + [new_state]))


# 2. 8-Queens Problem (Backtracking)
def queens_8():
    print("=== 2. 8-Queens Problem ===")
    N = 8
    board = [[0] * N for _ in range(N)]

    def is_safe(row, col):
        for i in range(row):
            if board[i][col] == 1:
                return False

        i, j = row - 1, col - 1
        while i >= 0 and j >= 0:
            if board[i][j] == 1:
                return False
            i -= 1
            j -= 1

        i, j = row - 1, col + 1
        while i >= 0 and j < N:
            if board[i][j] == 1:
                return False
            i -= 1
            j += 1

        return True

    def solve(row):
        if row == N:
            return True

        for col in range(N):
            if is_safe(row, col):
                board[row][col] = 1
                if solve(row + 1):
                    return True
                board[row][col] = 0

        return False

    solve(0)
    for row in board:
        print(row)
    print()


# 3. Water Jug Problem
def water_jug():
    print("=== 3. Water Jug Problem ===")
    jug4 = 0
    jug3 = 0

    print("Start:", (jug4, jug3))

    while jug4 != 2:
        if jug4 == 0:
            jug4 = 4
            print("Fill 4-gallon jug:", (jug4, jug3))
        elif jug3 == 3:
            jug3 = 0
            print("Empty 3-gallon jug:", (jug4, jug3))
        else:
            pour = min(jug4, 3 - jug3)
            jug4 -= pour
            jug3 += pour
            print("Pour 4-gal into 3-gal:", (jug4, jug3))
    print()


# 4. Cryptarithmetic Problem (SEND + MORE = MONEY)
def cryptarithmetic():
    print("=== 4. Cryptarithmetic Problem ===")
    for p in itertools.permutations(range(10), 8):
        s, e, n, d, m, o, r, y = p

        if s == 0 or m == 0:
            continue

        send = 1000*s + 100*e + 10*n + d
        more = 1000*m + 100*o + 10*r + e
        money = 10000*m + 1000*o + 100*n + 10*e + y

        if send + more == money:
            print("SEND =", send)
            print("MORE =", more)
            print("MONEY =", money)
            break
    print()


# 5. Missionaries and Cannibals Problem (DFS)
def missionaries_cannibals():
    print("=== 5. Missionaries and Cannibals (DFS) ===")
    moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]
    visited = set()

    def is_valid(m, c):
        if m < 0 or c < 0 or m > 3 or c > 3:
            return False
        if m > 0 and m < c:
            return False
        if (3 - m) > 0 and (3 - m) < (3 - c):
            return False
        return True

    def dfs(m, c, boat, path):
        if (m, c, boat) == (0, 0, 0):
            for state in path:
                print(state)
            return True

        visited.add((m, c, boat))

        for dm, dc in moves:
            if boat == 1:
                nm, nc, nb = m - dm, c - dc, 0
            else:
                nm, nc, nb = m + dm, c + dc, 1

            if is_valid(nm, nc) and (nm, nc, nb) not in visited:
                if dfs(nm, nc, nb, path + [(nm, nc, nb)]):
                    return True

        return False

    dfs(3, 3, 1, [(3, 3, 1)])
    print()


if __name__ == "__main__":
    puzzle_8()
    queens_8()
    water_jug()
    cryptarithmetic()
    missionaries_cannibals()
