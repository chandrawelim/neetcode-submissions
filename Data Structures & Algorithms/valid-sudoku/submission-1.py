class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Check rows
        for r in range(9):
            temp = []
            for c in range(9):
                item = board[r][c]
                if item != ".":
                    if item in temp:
                        return False
                    temp.append(item)

        # Check columns
        for c in range(9):
            temp = []
            for r in range(9):
                item = board[r][c]
                if item != ".":
                    if item in temp:
                        return False
                    temp.append(item)

        # Check 3x3 boxes
        for box_row in range(0, 9, 3):      # 0, 3, 6
            for box_col in range(0, 9, 3):  # 0, 3, 6
                temp = []
                for i in range(3):
                    for j in range(3):
                        item = board[box_row + i][box_col + j]
                        if item == ".":
                            continue
                        else:
                            if item not in temp:
                                temp.append(item)
                            else:
                                # duplicated
                                return False

        return True
