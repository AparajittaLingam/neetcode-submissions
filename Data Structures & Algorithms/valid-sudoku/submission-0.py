class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue              # skip empty cells
                box = (r//3,c//3)                 # 1. which box?
                if val in rows[r] or val in cols[c] or val in boxes[box]:     # 2. already seen in the row, column or box?
                    return False
                rows[r].add(val)
                cols[c].add(val)
                boxes[box].add(val)                    # 3. add val to all three sets
        return True
        