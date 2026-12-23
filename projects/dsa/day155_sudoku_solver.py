
class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        # Store existing numbers
        for r in range(9):
            for c in range(9):
                value = board[r][c]

                if value != ".":
                    box = (r // 3) * 3 + (c // 3)
                    rows[r].add(value)
                    cols[c].add(value)
                    boxes[box].add(value)

        def backtrack():
            for r in range(9):
                for c in range(9):
                    if board[r][c] == ".":
                        box = (r // 3) * 3 + (c // 3)

                        for num in "123456789":
                            if (
                                num not in rows[r]
                                and num not in cols[c]
                                and num not in boxes[box]
                            ):
                                board[r][c] = num
                                rows[r].add(num)
                                cols[c].add(num)
                                boxes[box].add(num)

                                if backtrack():
                                    return True

                                # Undo the placement
                                board[r][c] = "."
                                rows[r].remove(num)
                                cols[c].remove(num)
                                boxes[box].remove(num)

                        return False

            return True

        backtrack()
