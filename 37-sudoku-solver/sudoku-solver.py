from typing import List


class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empties = []

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    empties.append((r, c))
                else:
                    rows[r].add(val)
                    cols[c].add(val)
                    boxes[(r // 3) * 3 + (c // 3)].add(val)

        def backtrack(index: int) -> bool:
            if index == len(empties):
                return True

            best = index
            best_choices = None
            for i in range(index, len(empties)):
                r, c = empties[i]
                box = (r // 3) * 3 + (c // 3)
                choices = {
                    str(num)
                    for num in range(1, 10)
                    if str(num) not in rows[r]
                    and str(num) not in cols[c]
                    and str(num) not in boxes[box]
                }
                if best_choices is None or len(choices) < len(best_choices):
                    best = i
                    best_choices = choices
                if len(best_choices) == 1:
                    break

            empties[index], empties[best] = empties[best], empties[index]
            r, c = empties[index]
            box = (r // 3) * 3 + (c // 3)

            for val in best_choices:
                board[r][c] = val
                rows[r].add(val)
                cols[c].add(val)
                boxes[box].add(val)

                if backtrack(index + 1):
                    return True

                rows[r].remove(val)
                cols[c].remove(val)
                boxes[box].remove(val)
                board[r][c] = "."

            empties[index], empties[best] = empties[best], empties[index]
            return False

        backtrack(0)
