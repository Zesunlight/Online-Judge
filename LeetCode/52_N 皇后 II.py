"""
    Problem: 52. N 皇后 II
    Website: https://leetcode-cn.com/problems/n-queens-ii/
    Difficulty: Hard
    Author: ZYZ
    Language: Python3
    Result: 
    Runtime: 
    Memory Usage:
"""

class Solution:
    def totalNQueens(self, n: int) -> int:
        solve = 0
        board = [['.'] * n for _ in range(n)]

        def put(current: int):
            nonlocal solve
            for j in range(n):
                # current, j 这个位置可以放吗
                if valid(current, j):
                    board[current][j] = 'Q'
                    if current == n - 1:
                        solve += 1
                    else:
                        put(current + 1)
                    board[current][j] = '.'

        def valid(x, y):
            init_x, init_y = x, y
            for i in range(x):
                if board[i][y] == 'Q':
                    return False
            while x-1 >= 0 and y-1 >= 0:
                x, y = x-1, y-1
                if board[x][y] == 'Q':
                    return False
            x, y = init_x, init_y
            while x-1 >= 0 and y+1 < n:
                x, y = x-1, y+1
                if board[x][y] == 'Q':
                    return False
            return True

        put(0)
        return solve

class Solution2:
    def totalNQueens(self, n: int) -> int:
        def backtrack(row: int) -> int:
            if row == n:
                return 1
            else:
                count = 0
                for i in range(n):
                    if i in columns or row - i in diagonal1 or row + i in diagonal2:
                        continue
                    columns.add(i)
                    diagonal1.add(row - i)
                    diagonal2.add(row + i)
                    count += backtrack(row + 1)
                    columns.remove(i)
                    diagonal1.remove(row - i)
                    diagonal2.remove(row + i)
                return count
                    
        columns = set()
        diagonal1 = set()
        diagonal2 = set()
        return backtrack(0)

# 作者：力扣官方题解
# 链接：https://leetcode.cn/problems/n-queens-ii/solutions/449388/nhuang-hou-ii-by-leetcode-solution/
# 来源：力扣（LeetCode）
# 著作权归作者所有。商业转载请联系作者获得授权，非商业转载请注明出处。


class Solution3:
    def totalNQueens(self, n: int) -> int:
        ans = 0
        col = [False] * n
        diag1 = [False] * (n * 2 - 1)
        diag2 = [False] * (n * 2 - 1)
        def dfs(r: int) -> None:
            if r == n:
                nonlocal ans
                ans += 1  # 找到一个合法方案
                return
            for c, ok in enumerate(col):
                if not ok and not diag1[r + c] and not diag2[r - c]:
                    col[c] = diag1[r + c] = diag2[r - c] = True
                    dfs(r + 1)
                    col[c] = diag1[r + c] = diag2[r - c] = False  # 恢复现场
        dfs(0)
        return ans

# 作者：灵茶山艾府
# 链接：https://leetcode.cn/problems/n-queens-ii/solutions/2381883/hui-su-miao-sha-nhuang-hou-yi-ge-shi-pin-l41l/
# 来源：力扣（LeetCode）
# 著作权归作者所有。商业转载请联系作者获得授权，非商业转载请注明出处。