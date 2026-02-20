import math

class BaseSudoku:
    def __init__(self, dimension, createCell, type):
        self.dimension = dimension # = rho*rho
        self.type = type # Enumeration: ('Normal', 'Jigsaw', 'Hyper', 'Samurai', 'X' )
        self.sudoku = []  # the sudoku arranged by rows and columns
        ???? Grupperne er sudoku type specfikke, så giver det mening at have dem i en base klasse?
        self.groups = []  # the soudoku arranged by groups of cells. One cell may belong to more groups
        if 
        for g in range(self.dimension):
            self.groups.append([])
        for r in range(self.dimension):
            row = []            
            for c in range(self.dimension):
                cell = createCell(self.dimension, r, c)  # calls the specific sudoku cell creator
                self.groups[?????].append(cell)
                row.append( cell )
            self.sudoku.append(row)

    @property
    def Dimension(self):
        return self.dimension
    
    @property
    def Type(self):
        return self.type
    
    @property
    def Solved(self):
        #result = True # init result before use
        for r in range(self.dimension):
            for c in range(self.dimension):
                #result = result and self.sudoku[r][c].Solved
                result = self.sudoku[r][c].Solved
                if not result:
                    break
            if not result:
                break
        return result # returns false at first unsolved cell found
    
    @property
    def Changed(self):
        result = False  # init result before use
        for r in range(self.dimension):
            for c in range(self.dimension):
                #result = result or self.sudoku[r][c].Changed
                result = self.sudoku[r][c].Changed
                if result:
                    break
            if result:
                break
        return result # returns true at first changed cell

    def DoChange(self):
        for r in range(self.dimension):
            for c in range(self.dimension):
                self.sudoku[r][c].DoChange()
    
    def CheckCellsConstrain(self, cell1, cell2):
        # returns true when any of the cells is unsolved, or numbers are not equal
        return (not cell1.Solved or not cell2.Solved) or (cell1.Number != cell2.Number)

    def CheckRow(self):
        result = True
        for row in range(self.dimension):
            for column1 in range(self.dimension-1):
                for column2 in range(column1+1,self.dimension):
                    result = self.CheckCellsConstrain(self.sudoku[row][column1], self.sudoku[row][column2])
                    if not result:
                        break
                if not result:
                    break
            if not result:
                break
        return result
    
    def CheckColumn(self):
        result = True
        for column in range(self.dimension):
            for row1 in range(self.dimension-1):
                for row2 in range(row1+1,self.dimension):
                    result = self.CheckCellsConstrain(self.sudoku[row1][column], self.sudoku[row2][column])
                    if not result:
                        break
                if not result:
                    break
            if not result:
                break
        return result

    def CheckGroup(self):
        result = True
        for group in self.groups:
            for cell1 in range(self.dimension-1):
                for cell2 in range(cell1+1, self.dimension):
                    result = self.CheckCellsConstrain(group[cell1], group[cell2])
                    if not result:
                        break
                if not result:
                    break
            if not result:
                break
        return result

    def Check(self):
        # Check sudoku's constraints are fulfilled
        return self.CheckRow() and self.CheckColumn() and self.CheckGroup()

    def SetSingleCandidatesAsnewNumber(self):
        sb = []  # String Builder
        for row in range( 0, self.dimension):
            for col in range( 0, self.dimension):
                newNumber = self.sudoku[row][col].SetSingleCandidateToNewNumber()
                if newNumber != 0:
                    # return message like '[2][4] = 5, [3][6] = 2,'
                    sb.append("[" + str(row))
                    sb.append("][]" + str(col))
                    sb.append("] = " + str(newNumber) + ", ")
        return ''.join(sb)

    def GetCell(self, r, c):
        return self.sudoku[r][c]

    def SetCell(self, r, c, cell):
        self.sudoku[r][c] = cell

    @property
    def Sudoku(self):
        return self.sudoku

    @property
    def Groups(self):
        return self.groups
    
    def Set( self, row, col, number, isInitial=False):
        self.sudoku[row][col].SetNumber(number, isInitial)

    def SetRow( self, row, numbers):
        # For setting up test sudokus easier, 0 is no number to set
        for col in range(0, self.dimension):
            if 0 < numbers[col] and numbers[col] <= self.dimension:
                self.sudoku[row][col].SetNumber(numbers[col], True)

    def Get( self, row, col):
        return self.sudoku[row][col].Number

    def RemoveCandidatesInRowForNumber( self, row, number):
        # remove candidates in column
        for column in range( 0, self.dimension):
            self.sudoku[row][column].Remove(number)        

    def RemoveCandidatesInColumnForNumber( self, column, number):
        # remove candidates in column
        for row in range( 0, self.dimension):
            self.sudoku[row][column].Remove(number)        

    def RemoveCandidatesInGroupForNumber( self, group, number):
        # remove candidates in group for normal, jigsaw and samurai sudoku
        for cell in self.groups[group]:
            cell.Remove(number)

    def FindPossibleCandidatesBase(self, removeCandidatesHook):
        # find solved
        cellsSolved = []
        for row in range( 0, self.dimension):
            for column in range( 0, self.dimension):
                if self.sudoku[row][column].Solved:
                    cellsSolved.append(self.sudoku[row][column])

        # remove candidates
        for cell in cellsSolved:
            self.RemoveCandidatesInRowForNumber( cell.Row, cell.Number)
            self.RemoveCandidatesInColumnForNumber( cell.Column, cell.Number)
            removeCandidatesHook( cell ) # remove from square, cross, group or other formation

    def FindHiddenSingleRow(self, row, column, candidate):
        # check if candidate is unique row-wise, break at first non-unique encounter
        for c in range(0, self.dimension):
            if not ( ( self.sudoku[row][c].Solved) or (column == c) ):
                # cell to check is not solved and not the same we check unique candidate for
                unique = candidate not in self.sudoku[row][c].Candidates
                if not unique:
                    break
        return unique

    def FindHiddenSingleColumn(self, row, column, candidate):
        # check candidate is unique column-wise, break at first non-unique encounter
        for r in range(0, self.dimension):
            if not ( ( self.sudoku[r][column].Solved) or (row == r) ):
                # cell to check is not solved and not the same we check unique candidate for
                unique = candidate not in self.sudoku[r][column].Candidates
                if not unique:
                    break
        return unique

    def FindHiddenSingleGroup(self, row, column, group, candidate):
        # check if candidate is unique group-wise, break at first non-unique encounter
        for cellInGroup in group:
            if not ( ( cellInGroup.Solved) or (row == cellInGroup.Row and column == cellInGroup.Column) ):
                # cell to check is not solved and not the same we check unique candidate for
                unique = candidate not in cellInGroup.Candidates
                if not unique:
                    break
        return unique

    def FindHiddenSingleForCell(self, cell):
        # Identify if one of the cell's candidates is unique in the row, column or group
        for candidate in cell.Candidates:
            unique = self.FindHiddenSingleRow(cell.Row, cell.Column, candidate)
            if unique:
                # Found a unique candidate stop candidate loop
                break
            unique = self.FindHiddenSingleColumn(cell.Row, cell.Column, candidate)
            if unique:
                # Found a unique candidate stop candidate loop
                break
            group = self.Groups[cell.Group]
            unique = self.FindHiddenSingleGroup(cell.Row, cell.Column, group, candidate)
            if unique:
                # Found a unique candidate stop candidate loop
                break
        if unique:
            cell.SetSingleCandidate(candidate)
