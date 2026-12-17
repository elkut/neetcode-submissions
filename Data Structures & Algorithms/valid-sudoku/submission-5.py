class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        columns = defaultdict(set)
        squares = defaultdict(set)

        for r in range(9):
            for c in range(9):
                # [0][0] => [0][1]
                curr = board[r][c]

                if curr == ".":
                    continue

                if (
                    curr in rows[r]
                    or curr in columns[c]
                    or curr in squares[(r // 3, c // 3)]
                ):
                    return False

                rows[r].add(curr)
                columns[c].add(curr)
                squares[(r//3, c//3)].add(curr)

        return True
