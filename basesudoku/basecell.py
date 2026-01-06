import math

class BaseCell:
    def __init__(self, dim, row, col, group):
        self.number = 0 # 0 means not solved, 1 - n means solved
        self.dimension = dim # 4=2x2, 9=3x3, 16=4x4, 25=5x5 ...
        self.row=row # row and column are 0 based
        self.column=col
        self.newNumber = 0 # new number when changed
        self.newCandidates = [] # Er vektoren nødvendig? new candidates when changed 
        self.candidates = []
        for col in range(1, 1+self.dimension):
            self.candidates.append(col)
        self.group = group # Group index
        self.changed = False # newNumber set Hvad skal flaget vise?
        self.isInitial = False # is true, when the number is given for the puzzle
        self.pairMark = False # is True when the cell contains a pair that another cell also has in the 
                              # group, row or column. The pair mark means it can be shown.

    @property
    def Dimension(self):
        return self.dimension

    @property
    def Row(self):
        return self.row

    @property
    def Column(self):
        return self.column

    @property
    def Group(self):
        # Returns the index of the group
        return self.group
    
    @property
    def Number(self):
        return self.number

    @Number.setter
    def Number(self, n): # It doesn't work for inherited class calling base class property?
        self.SetNumber(n)

    def SetNumber(self, n, isInitial=False):
        # Assigning to Number means the cell is flagged changed and newNumber holds the solution for the cell
        if 0 < n and n <= self.dimension:
            if isInitial:
                # Initital number is used, when the sudoku is cleared for retry
                self.isInitial = isInitial
                self.number = n
            else:
                self.newNumber = n
                # clear list of candidates and set the only one
                self.candidates.clear()
                self.newCandidates.clear()
                self.changed = True
        else:
            raise ValueError

    @property
    def NewNumber(self):
        ### Used in tests 
        result = 0
        if self.changed:
            result = self.newNumber
        return result

    @property
    def Solved(self):
        return self.number != 0

    @property
    def IsInitial(self):
        return self.isInitial

    @property
    def Changed(self):
        return self.changed
    
    def DoChange(self):
        # Sets the solution, when newNumber holds a solution and clears list of candidates
        # Clears temporary variables newNumber and newCandidates and changed flag
        if not self.Solved and self.changed:
            if self.newNumber != 0:
                self.number = self.newNumber
                self.candidates.clear()
            # Refactor: Can I avoid the copy and clear lists of candidates and newCandidates?
            if self.newCandidates != []:
                self.candidates.clear()
                self.candidates = self.newCandidates.copy()
            self.newCandidates.clear()
            self.newNumber = 0
            self.changed = False

    def SetSingleCandidateToNewNumber(self):
        result = 0
        if len(self.candidates) == 1:
            # only one candidate left, set cell newNumber and flag changed
            if self.candidates[0] != 0:
                self.newNumber = self.candidates[0]
                result = self.newNumber
                self.changed = True
            else:
                raise ValueError
        return result

    @property
    def Candidates(self):
        result = []
        if not self.Solved:            
            result = self.candidates
        return result

    @property
    def NewCandidates(self):
        return self.newCandidates

    def MarkPair(self):
        self.pairMark = True

    @property
    def Pair(self):
        return self.pairMark

    def Remove(self, candidateToRemove):
        if 0 < candidateToRemove and candidateToRemove <= self.dimension:
            if not self.Solved:
                if (not self.changed) or self.newCandidates == []:
                    self.newCandidates = self.candidates.copy() # copy so new candidates are a new list object
                if candidateToRemove in self.newCandidates:
                    self.changed = True
                    self.newCandidates.remove(candidateToRemove)
        else:
            raise ValueError

    def SetSingleCandidate(self, candidate):
        if not self.Solved:
            if (not self.changed) or self.newCandidates == []:
                self.newCandidates = self.candidates.copy() # copy so newCandidates is a new list of candidates            
            self.newCandidates.clear()
            self.newCandidates.append(candidate)
            self.changed = True

    def CountAndSetFirstCellForSingleCandidate(self, singleCandidate, count, firstCell):
        # Jump over solved cells.
        candidates = self.candidates
        if self.changed:   # 
            candidates = self.newCandidates
        if (not self.Solved) and singleCandidate in candidates:
            count += 1
            if count==1:
                firstCell = self  # return this as first just in case it's the only one
        return (count, firstCell)