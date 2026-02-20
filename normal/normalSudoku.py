from basesudoku.basesudoku import BaseSudoku
from basesudoku.basecell import BaseCell
import math

class NormalSudoku(BaseSudoku):
    def __init__(self, dimension):
        self.state = 0
        super().__init__(dimension, self.createCell, 'Normal')
        self.start=0
        self.findPossibleCandidates = 1
        self.findSingles = 2
        self.findNakedPairsRow = 3
        self.findNakedPairsColumn = 4
        self.findNakedPairsGroup = 5
        self.updateSudoku = 99
        self.done = 100
        self.ConstraintChecked = False
        self.steps = {  self.start:                  'Set single candidate in cells for: '
                      , self.findPossibleCandidates: 'Find possible candidates:'
                      , self.findSingles:            'Find single candidate in row, column and group: '
                      , self.findNakedPairsRow:      'Find naked pairs row wise: '
                      , self.findNakedPairsColumn:   'Find naked pairs column wise:'
                      , self.findNakedPairsGroup:    'Find naked pairs 3x3 square wise:'
                      , self.updateSudoku:           'Update sudoku'
                      , self.done:                   'Done, solved'}

    def createCell(self, dim, rw, cl):
        rho = round(math.sqrt(self.dimension))
        group = (rw//rho)*rho + (cl//rho) # upper left square is indexed 0, next to the right 1, and so forth.
        cell = BaseCell( dim, rw, cl, group)
        return cell    
       
    def GetState(self):
        return self.state
    
    def RemoveCandidatesHook( self, cell):
        # Common with JigSaw
        self.RemoveCandidatesInGroupForNumber( cell.Group, cell.Number)

    def FindPossibleCandidates(self):
        # Common with JigSaw
        self.FindPossibleCandidatesBase(self.RemoveCandidatesHook)

    def SetSingles(self):
        self.FindSinglesBase(self.FindSinglesGroup) # TODO findes ikke mere  # uses standard base hook

    def GetCellsWithPairOfCandidates(self, cellsWithPairs):
        # helper function returns tuple with two cells and a set with the two numbers in the pair
        # otherwise empty arrays. Argument cellsWithPair have to have two candidates in each cell.
        result = ([], [])
        if cellsWithPairs != []:
            # The array holds a possible naked pair, find it
            # pair cell i with other cell j in the list of cells with pairs
            for i in range(len(cellsWithPairs)-1):            
                for j in range(i+1,len(cellsWithPairs)):
                    # make a union of the two pairs in cell i and j with two numbers
                    pairsOfCandidates = set(cellsWithPairs[i].Candidates) | set(cellsWithPairs[j].Candidates) 
                    if len(pairsOfCandidates) == 2:
                        # Found a pair of matching numbers
                        # Set marks for the pairs for the view
                        cellsWithPairs[i].MarkPair()
                        cellsWithPairs[j].MarkPair()
                        cellsWithSamePair = []
                        cellsWithSamePair.append(cellsWithPairs[i])
                        cellsWithSamePair.append(cellsWithPairs[j])
                        result = (cellsWithSamePair,pairsOfCandidates)
                        break; # break so only one naked pair is in cellsWithSamePair
        return result

    def IsRowAndColumnInCellsPaired( self, row, column, cellsWithSamePair):
        # helper function returns true when the row and column is the same as for one of the cells in
        # cellsWithSamePair.
        result = False
        for cell in cellsWithSamePair:
            result = cell.Row == row and cell.Column == column
            if result: # break at first hit
                break
        return result

    def RemoveCandiatesForPairFound(self, cellsWithSamePair, pairsOfCandidates, cell):
        # Removes candidates in pairOfCandidateNumbers from the cell, when
        # the cell is not solved cell and the cell is not one of the two cells holding the pair
        # returns string like: '[2][4] removed candidates 1, 6,'
        sb = [] # stringbuilder
        if not (cell.Solved or self.IsRowAndColumnInCellsPaired( cell.Row, cell.Column, cellsWithSamePair)):
            sb.append( '[') 
            sb.append(str(cell.Row))
            sb.append( '][')
            sb.append(str(cell.Column))
            sb.append( '] removed candidates: ')
            for candiateToRemove in pairsOfCandidates:
                cell.Remove(candiateToRemove)             
                sb.append( str(candiateToRemove))
                sb.append( ', ')
        return ''.join(sb)

    def GetCellsWithAPairForRow(self, row):
        # Helper function iterates through row to find cells with two candidates
        # returns a list of cells with a pair of two candidates
        cellsWithAPair = []
        for column in range(self.dimension):
            if (not self.sudoku[row][column].Solved) and len(self.sudoku[row][column].Candidates) == 2:
                cellsWithAPair.append(self.sudoku[row][column])
        return cellsWithAPair
    
    def FindNakedPairRow(self):        
        # returns string like
        # 'pair in row for cell[2][4] removed candidates 1, 6, cell[2][6] removed candidates 1, 6'
        sb = [] # stringbuilder
        sb.append(' pair in row for')
        for row in range(self.dimension):
            # Get all candidate pairs per row
            cellsWithAPair = self.GetCellsWithAPairForRow(row)
            # Find pairs of numbers from two cells with the same pair of candidates
            (cellsWithSamePair,pairsOfCandidates) = self.GetCellsWithPairOfCandidates(cellsWithAPair)
            # remove candidates from all other cells of the row that is in the set pairsOfCandidateNumbers
            if pairsOfCandidates != []:
                for column in range(self.dimension):
                    sb.append(' cell')
                    mes = self.RemoveCandiatesForPairFound( cellsWithSamePair, pairsOfCandidates, self.sudoku[row][column])
                    sb.append(mes)
        return ''.join(sb)

    def FindNakedPairsColumn(self):
        #
        # HER TIL refaktor som for row
        #
        for column in range(self.dimension):
            # Get all candidate pairs per column
            cellsWithPairs = []
            for row in range(self.dimension):
                if (not self.sudoku[row][column].Solved) and len(self.sudoku[row][column].Candidates) == 2:
                    cellsWithPairs.append(self.sudoku[row][column])
            # Find pairs of numbers from two cells with the same pair of candidates
            pairsOfCandidateNumbers = self.GetCellsWithPairOfCandidates(cellsWithPairs)
            # remove candidates from all other cells of the column that are in pairsOfCandidateNumbers
            for row in range(self.dimension):
                self.RemoveCandiatesForPairFound( cellsWithPairs, pairsOfCandidateNumbers, self.sudoku[row][column])

    def FindNakedPairsGroup(self):
        #
        # HER TIL refaktor som for row
        #
        for group in range(self.dimension):
            # Get all candidate pairs per group
            cellsWithPairs = []
            for cell in self.groups[group]:
                if (not cell.Solved) and len(cell.Candidates) == 2:
                    cellsWithPairs.append(cell)
            # Find pairs of numbers from two cells with the same pair of candidates
            pairsOfCandidateNumbers = self.GetCellsWithPairOfCandidates(cellsWithPairs)
            # remove candidates from all other cells of the row that are in pairs
            for cell in self.groups[group]:
                self.RemoveCandiatesForPairFound( cellsWithPairs, pairsOfCandidateNumbers, cell)

    def TakeStep(self):
        # TODO add more rules and more states
        # TODO refactor to state table
        if not self.ConstraintChecked:
            self.ConstraintChecked = self.Check()
            if not self.ConstraintChecked:
                log = 'Sudoku is bad. It has two or more cells with same number'                
        if not self.Solved and self.ConstraintChecked:
            log = self.steps[self.state]
            match self.state:
                case self.start:
                    message = self.SetSingleCandidatesAsnewNumber()
                    if self.Changed:
                        log = log + message
                        self.state = self.updateSudoku
                    else:
                        log = log + ", no"
                        self.state = self.findPossibleCandidates
                        
                case self.findPossibleCandidates:
                    self.FindPossibleCandidates()
                    if self.Changed:
                        log = log + ", yes"
                        self.state = self.updateSudoku
                    else:
                        log = log + ", no"
                        self.state = self.findSingles

                case self.findSingles:
                    self.SetSingles()
                    # TODO refactor log beskeder så de bliver pæne i dialogen
                    if self.Changed:
                        log = log + ", yes"
                        self.state = self.updateSudoku
                    else:
                        log = log + ", no"
                        self.state = self.findNakedPairsRow

                case self.findNakedPairsRow:
                    self.FindNakedPairRow()
                    if self.Changed:
                        log = log + ", yes"
                        self.state = self.updateSudoku
                    else:
                        log = log + ", no"
                        self.state = self.findNakedPairsColumn

                case self.findNakedPairsColumn:
                    # TODO refactor: self.FindNakedPairsColumn()
                    if self.Changed:
                        log = log + ", yes"
                        self.state = self.updateSudoku
                    else:
                        log = log + ", no"
                        self.state = self.findNakedPairsGroup
                case self.findNakedPairsGroup:
                    # TODO refactor: self.FindNakedPairsGroup()
                    if self.Changed:
                        log = log + ", yes"
                        self.state = self.updateSudoku
                    else:
                        log = log + ", no"
                case self.updateSudoku:
                    self.DoChange()
                    self.state = self.start
                    self.ConstraintChecked = self.Check()
                    if not self.ConstraintChecked:
                        log = log + ' Sudoku is bad, two or more cells have same number'
        else:
            log = self.steps[5]

        return log
   