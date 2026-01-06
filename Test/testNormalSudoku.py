import unittest
import math

from normal import normal
from normal.normalSudoku import NormalSudoku

if __name__ == '__main__':
    unittest.main()

class TestNormalSudoku(unittest.TestCase):

    def testConstructorOk(self):
                # Arrange
        dimension = 4
        dut = self.create4x4TestSudoku( dimension)

        # Act
        resultDim = dut.Dimension
        resultSudoku = dut.Sudoku

        # Assert
        # 4x4 sudoku constructed
        #    Sudoku     Candidates  
        #    0 1 2 3    0
        #   ---------  -----------------------------------------
        # 0 ! . !3. !  !(1,2,3,4).(1,2,3,4)!-        .(1,2,3,4)!
        # 1 !4. ! . !  !-        .(1,2,3,4)!(1,2,3,4).(1,2,3,4)!
        #   !-.-!-.-!  !---------.---------!---------.---------! 
        # 2 ! . ! .1!  !(1,2,3,4)!(1,2,3,4)!(1,2,3,4).-        !
        # 3 ! .4! . !  !(1,2,3,4)!-        !(1,2,3,4).(1,2,3,4)!
        #   ---------  -----------------------------------------
        self.assertEqual(dimension, resultDim)
        self.assertFalse(resultSudoku[0][0].Solved)
        self.assertTrue(resultSudoku[1][0].Solved)
        self.assertEqual(4, resultSudoku[1][0].Number)

    def testGetCellsWithAPairForRowPositive(self):
        #   !----------------------------------------------------------------------------------------------------!
        # 0 !4. . ! . . !9.3.8! !-      .{1,6}  .{1,6}  !(1,2,5).(1,2,5,6,7).(2,5,6,7)!-    .-          .-       !
        # 1 ! .3.2! .9.4!1. . ! !(7,8)  .-      .-      !(5,8)  .-          .-        !-    .(5,6)      .(5,6,7) !
        # 2 ! .9.5!3. . !2.4. ! !(1,7,8).-      .-      !-      .(1,6,7,8)  .{7,6}    !-    .-          .{7,6}   !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 3 !3.7. !6. .9! . .4! !-      .-      .(1,8)  !-      .(2,5,8)    .-        !(5,8).(1,2,5,8)  .-       !
        # 4 !5.2.9! . .1!6.7.3! !-      .-      .-      !(4,8)  .(4,8)      .-        !-    .-          .-       !
        # 5 !6. .4!7. .3! .9. ! !-      .(1,8)  .-      !-      .(2,5,8)    .-        !(5,8).-          .(1,2,5) !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 6 !9.5.7! . .8!3. . ! !-      .-      .-      !(1,2,4).(1,2,4,6)  .-        !-   .(1,2,6)    .(1,2,6)  !
        # 7 ! . .3!9. . !4. . ! !(1,8)  .(1,6,8).-      !-      .(1,2,5,6,7).(2,5,6,7)!-   .(1,2,5,6,8).(1,2,5,6)!
        # 8 !2.4. ! .3. !7. .9! !-      .-      .(1,6,8)!(1,5)  .-          .(5,6)    !-   .(1,5,6,8)  .-        !
        #   !----------------------------------------------------------------------------------------------------!
        #Arrange
        dut = self.create9x9TestSudokuNakedPairRowAndGroup()
        dut.FindPossibleCandidates()
        dut.SetSingleCandidatesAsnewNumber()
        dut.DoChange() # now the sudoku should like above
        row = 1 # Second row holds three cells with a pair of candidates, althoug there not a naked pair

        #Act
        cellsWithAPair = dut.GetCellsWithAPairForRow(row)

        #Assert
        self.assertTrue(len(cellsWithAPair) == 3)
        self.assertTrue(cellsWithAPair[1].Column == 3)
        self.assertTrue(len(cellsWithAPair[1].Candidates) == 2)
        self.assertIn(5, cellsWithAPair[1].Candidates)
        self.assertIn(8, cellsWithAPair[1].Candidates)

    def testGetCellsWithAPairForRowNegative(self):
        #   !----------------------------------------------------------------------------------------------------!
        # 0 !4. . ! . . !9.3.8! !-      .{1,6}  .{1,6}  !(1,2,5).(1,2,5,6,7).(2,5,6,7)!-    .-          .-       !
        # 1 ! .3.2! .9.4!1. . ! !(7,8)  .-      .-      !(5,8)  .-          .-        !-    .(5,6)      .(5,6,7) !
        # 2 ! .9.5!3. . !2.4. ! !(1,7,8).-      .-      !-      .(1,6,7,8)  .{7,6}    !-    .-          .{7,6}   !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 3 !3.7. !6. .9! . .4! !-      .-      .(1,8)  !-      .(2,5,8)    .-        !(5,8).(1,2,5,8)  .-       !
        # 4 !5.2.9! . .1!6.7.3! !-      .-      .-      !(4,8)  .(4,8)      .-        !-    .-          .-       !
        # 5 !6. .4!7. .3! .9. ! !-      .(1,8)  .-      !-      .(2,5,8)    .-        !(5,8).-          .(1,2,5) !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 6 !9.5.7! . .8!3. . ! !-      .-      .-      !(1,2,4).(1,2,4,6)  .-        !-   .(1,2,6)    .(1,2,6)  !
        # 7 ! . .3!9. . !4. . ! !(1,8)  .(1,6,8).-      !-      .(1,2,5,6,7).(2,5,6,7)!-   .(1,2,5,6,8).(1,2,5,6)!
        # 8 !2.4. ! .3. !7. .9! !-      .-      .(1,6,8)!(1,5)  .-          .(5,6)    !-   .(1,5,6,8)  .-        !
        #   !----------------------------------------------------------------------------------------------------!
        #Arrange
        dut = self.create9x9TestSudokuNakedPairRowAndGroup()
        dut.FindPossibleCandidates()
        dut.SetSingleCandidatesAsnewNumber()
        dut.DoChange() # now the sudoku should like above
        row = 6 # Sixth row holds no cells with a pair of candidates

        #Act
        cellsWithAPair = dut.GetCellsWithAPairForRow(row)

        #Assert
        self.assertTrue(len(cellsWithAPair) == 0)

    def testGetCellsWithPairOfCandidatesPositive(self):
        #   !----------------------------------------------------------------------------------------------------!
        # 0 !4. . ! . . !9.3.8! !-      .{1,6}  .{1,6}  !(1,2,5).(1,2,5,6,7).(2,5,6,7)!-    .-          .-       !
        # 1 ! .3.2! .9.4!1. . ! !(7,8)  .-      .-      !(5,8)  .-          .-        !-    .(5,6)      .(5,6,7) !
        # 2 ! .9.5!3. . !2.4. ! !(1,7,8).-      .-      !-      .(1,6,7,8)  .{7,6}    !-    .-          .{7,6}   !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 3 !3.7. !6. .9! . .4! !-      .-      .(1,8)  !-      .(2,5,8)    .-        !(5,8).(1,2,5,8)  .-       !
        # 4 !5.2.9! . .1!6.7.3! !-      .-      .-      !(4,8)  .(4,8)      .-        !-    .-          .-       !
        # 5 !6. .4!7. .3! .9. ! !-      .(1,8)  .-      !-      .(2,5,8)    .-        !(5,8).-          .(1,2,5) !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 6 !9.5.7! . .8!3. . ! !-      .-      .-      !(1,2,4).(1,2,4,6)  .-        !-   .(1,2,6)    .(1,2,6)  !
        # 7 ! . .3!9. . !4. . ! !(1,8)  .(1,6,8).-      !-      .(1,2,5,6,7).(2,5,6,7)!-   .(1,2,5,6,8).(1,2,5,6)!
        # 8 !2.4. ! .3. !7. .9! !-      .-      .(1,6,8)!(1,5)  .-          .(5,6)    !-   .(1,5,6,8)  .-        !
        #   !----------------------------------------------------------------------------------------------------!
        #Arrange
        dut = self.create9x9TestSudokuNakedPairRowAndGroup()
        dut.FindPossibleCandidates()
        dut.SetSingleCandidatesAsnewNumber()
        dut.DoChange() # now the sudoku should like above
        row = 0 # First row holds two cells with a naked pair of candidates
        cellsWithAPair = dut.GetCellsWithAPairForRow(row)

        #Act
        (cellsWithSamePair,pairsOfCandidates) = dut.GetCellsWithPairOfCandidates(cellsWithAPair)

        #Assert
        self.assertTrue (len(cellsWithSamePair)==2)
        self.assertTrue(cellsWithSamePair[0].Row == 0)
        self.assertTrue(cellsWithSamePair[0].Column == 1)
        self.assertTrue(cellsWithSamePair[1].Row == 0)
        self.assertTrue(cellsWithSamePair[1].Column == 2)
        self.assertTrue (len(pairsOfCandidates)==2)
        self.assertIn(1,pairsOfCandidates)
        self.assertIn(6,pairsOfCandidates)

    def testGetCellsWithPairOfCandidatesNegative(self):
        #   !----------------------------------------------------------------------------------------------------!
        # 0 !4. . ! . . !9.3.8! !-      .{1,6}  .{1,6}  !(1,2,5).(1,2,5,6,7).(2,5,6,7)!-    .-          .-       !
        # 1 ! .3.2! .9.4!1. . ! !(7,8)  .-      .-      !(5,8)  .-          .-        !-    .(5,6)      .(5,6,7) !
        # 2 ! .9.5!3. . !2.4. ! !(1,7,8).-      .-      !-      .(1,6,7,8)  .{7,6}    !-    .-          .{7,6}   !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 3 !3.7. !6. .9! . .4! !-      .-      .(1,8)  !-      .(2,5,8)    .-        !(5,8).(1,2,5,8)  .-       !
        # 4 !5.2.9! . .1!6.7.3! !-      .-      .-      !(4,8)  .(4,8)      .-        !-    .-          .-       !
        # 5 !6. .4!7. .3! .9. ! !-      .(1,8)  .-      !-      .(2,5,8)    .-        !(5,8).-          .(1,2,5) !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 6 !9.5.7! . .8!3. . ! !-      .-      .-      !(1,2,4).(1,2,4,6)  .-        !-   .(1,2,6)    .(1,2,6)  !
        # 7 ! . .3!9. . !4. . ! !(1,8)  .(1,6,8).-      !-      .(1,2,5,6,7).(2,5,6,7)!-   .(1,2,5,6,8).(1,2,5,6)!
        # 8 !2.4. ! .3. !7. .9! !-      .-      .(1,6,8)!(1,5)  .-          .(5,6)    !-   .(1,5,6,8)  .-        !
        #   !----------------------------------------------------------------------------------------------------!
        #Arrange
        dut = self.create9x9TestSudokuNakedPairRowAndGroup()
        dut.FindPossibleCandidates()
        dut.SetSingleCandidatesAsnewNumber()
        dut.DoChange() # now the sudoku should like above
        row = 1 # Second row holds three cells with a pair of candidates, althoug there not a naked pair
        cellsWithAPair = dut.GetCellsWithAPairForRow(row)

        #Act
        (cellsWithSamePair,pairsOfCandidates) = dut.GetCellsWithPairOfCandidates(cellsWithAPair)

        #Assert
        self.assertTrue(cellsWithSamePair == [])
        self.assertTrue(pairsOfCandidates == [])

    def testIsRowAndColumnInCellsPairedPositive(self):
        #   !----------------------------------------------------------------------------------------------------!
        # 0 !4. . ! . . !9.3.8! !-      .{1,6}  .{1,6}  !(1,2,5).(1,2,5,6,7).(2,5,6,7)!-    .-          .-       !
        # 1 ! .3.2! .9.4!1. . ! !(7,8)  .-      .-      !(5,8)  .-          .-        !-    .(5,6)      .(5,6,7) !
        # 2 ! .9.5!3. . !2.4. ! !(1,7,8).-      .-      !-      .(1,6,7,8)  .{7,6}    !-    .-          .{7,6}   !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 3 !3.7. !6. .9! . .4! !-      .-      .(1,8)  !-      .(2,5,8)    .-        !(5,8).(1,2,5,8)  .-       !
        # 4 !5.2.9! . .1!6.7.3! !-      .-      .-      !(4,8)  .(4,8)      .-        !-    .-          .-       !
        # 5 !6. .4!7. .3! .9. ! !-      .(1,8)  .-      !-      .(2,5,8)    .-        !(5,8).-          .(1,2,5) !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 6 !9.5.7! . .8!3. . ! !-      .-      .-      !(1,2,4).(1,2,4,6)  .-        !-   .(1,2,6)    .(1,2,6)  !
        # 7 ! . .3!9. . !4. . ! !(1,8)  .(1,6,8).-      !-      .(1,2,5,6,7).(2,5,6,7)!-   .(1,2,5,6,8).(1,2,5,6)!
        # 8 !2.4. ! .3. !7. .9! !-      .-      .(1,6,8)!(1,5)  .-          .(5,6)    !-   .(1,5,6,8)  .-        !
        #   !----------------------------------------------------------------------------------------------------!
        #Arrange
        dut = self.create9x9TestSudokuNakedPairRowAndGroup()
        dut.FindPossibleCandidates()
        dut.SetSingleCandidatesAsnewNumber()
        dut.DoChange() # now the sudoku should like above
        row = 0 # First row holds two cells with a naked pair of candidates in column 1 and 2
        column = 2
        cellsWithAPair = dut.GetCellsWithAPairForRow(row)
        (cellsWithSamePair,pairsOfCandidates) = dut.GetCellsWithPairOfCandidates(cellsWithAPair)

        #Act
        result = dut.IsRowAndColumnInCellsPaired( row, column, cellsWithSamePair)

        #Assert
        self.assertTrue(result)

    def testIsRowAndColumnInCellsPairedNegative(self):
        #   !----------------------------------------------------------------------------------------------------!
        # 0 !4. . ! . . !9.3.8! !-      .{1,6}  .{1,6}  !(1,2,5).(1,2,5,6,7).(2,5,6,7)!-    .-          .-       !
        # 1 ! .3.2! .9.4!1. . ! !(7,8)  .-      .-      !(5,8)  .-          .-        !-    .(5,6)      .(5,6,7) !
        # 2 ! .9.5!3. . !2.4. ! !(1,7,8).-      .-      !-      .(1,6,7,8)  .{7,6}    !-    .-          .{7,6}   !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 3 !3.7. !6. .9! . .4! !-      .-      .(1,8)  !-      .(2,5,8)    .-        !(5,8).(1,2,5,8)  .-       !
        # 4 !5.2.9! . .1!6.7.3! !-      .-      .-      !(4,8)  .(4,8)      .-        !-    .-          .-       !
        # 5 !6. .4!7. .3! .9. ! !-      .(1,8)  .-      !-      .(2,5,8)    .-        !(5,8).-          .(1,2,5) !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 6 !9.5.7! . .8!3. . ! !-      .-      .-      !(1,2,4).(1,2,4,6)  .-        !-   .(1,2,6)    .(1,2,6)  !
        # 7 ! . .3!9. . !4. . ! !(1,8)  .(1,6,8).-      !-      .(1,2,5,6,7).(2,5,6,7)!-   .(1,2,5,6,8).(1,2,5,6)!
        # 8 !2.4. ! .3. !7. .9! !-      .-      .(1,6,8)!(1,5)  .-          .(5,6)    !-   .(1,5,6,8)  .-        !
        #   !----------------------------------------------------------------------------------------------------!
        #Arrange
        dut = self.create9x9TestSudokuNakedPairRowAndGroup()
        dut.FindPossibleCandidates()
        dut.SetSingleCandidatesAsnewNumber()
        dut.DoChange() # now the sudoku should like above
        row = 0 # First row holds two cells with a naked pair of candidates, but not in column 3, 4 or 5
        column = 3
        cellsWithAPair = dut.GetCellsWithAPairForRow(row)
        (cellsWithSamePair,pairsOfCandidates) = dut.GetCellsWithPairOfCandidates(cellsWithAPair)

        #Act
        result = dut.IsRowAndColumnInCellsPaired( row, column, cellsWithSamePair)

        #Assert
        self.assertFalse(result)

    def testRemoveCandiatesForPairFoundPositive(self):
        #   !----------------------------------------------------------------------------------------------------!
        # 0 !4. . ! . . !9.3.8! !-      .{1,6}  .{1,6}  !(1,2,5).(1,2,5,6,7).(2,5,6,7)!-    .-          .-       !
        # 1 ! .3.2! .9.4!1. . ! !(7,8)  .-      .-      !(5,8)  .-          .-        !-    .(5,6)      .(5,6,7) !
        # 2 ! .9.5!3. . !2.4. ! !(1,7,8).-      .-      !-      .(1,6,7,8)  .{7,6}    !-    .-          .{7,6}   !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 3 !3.7. !6. .9! . .4! !-      .-      .(1,8)  !-      .(2,5,8)    .-        !(5,8).(1,2,5,8)  .-       !
        # 4 !5.2.9! . .1!6.7.3! !-      .-      .-      !(4,8)  .(4,8)      .-        !-    .-          .-       !
        # 5 !6. .4!7. .3! .9. ! !-      .(1,8)  .-      !-      .(2,5,8)    .-        !(5,8).-          .(1,2,5) !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 6 !9.5.7! . .8!3. . ! !-      .-      .-      !(1,2,4).(1,2,4,6)  .-        !-   .(1,2,6)    .(1,2,6)  !
        # 7 ! . .3!9. . !4. . ! !(1,8)  .(1,6,8).-      !-      .(1,2,5,6,7).(2,5,6,7)!-   .(1,2,5,6,8).(1,2,5,6)!
        # 8 !2.4. ! .3. !7. .9! !-      .-      .(1,6,8)!(1,5)  .-          .(5,6)    !-   .(1,5,6,8)  .-        !
        #   !----------------------------------------------------------------------------------------------------!
        #Arrange
        dut = self.create9x9TestSudokuNakedPairRowAndGroup()
        dut.FindPossibleCandidates()
        dut.SetSingleCandidatesAsnewNumber()
        dut.DoChange() # now the sudoku should like above
        row = 0 # First row holds two cells with a naked pair of candidates, but in column 3, 4 or 5
        column = 4
        cellsWithAPair = dut.GetCellsWithAPairForRow(row)
        (cellsWithSamePair,pairsOfCandidates) = dut.GetCellsWithPairOfCandidates(cellsWithAPair)

        #Act
        cell = dut.Sudoku[row][column]
        result = dut.RemoveCandiatesForPairFound( cellsWithSamePair, pairsOfCandidates, cell)

        #Assert
        self.assertTrue(len(result) > 0)
        self.assertTrue(len(cell.Candidates) == 5)
        self.assertTrue(len(cell.NewCandidates) == 3)
        self.assertIn(1, cell.Candidates)
        self.assertNotIn(1, cell.NewCandidates)
        self.assertIn(6, cell.Candidates)
        self.assertNotIn(6, cell.NewCandidates)
        self.assertIn(5, cell.Candidates)
        self.assertIn(5, cell.NewCandidates)

    def testRemoveCandiatesForPairFoundNegative(self):
        #   !----------------------------------------------------------------------------------------------------!
        # 0 !4. . ! . . !9.3.8! !-      .{1,6}  .{1,6}  !(1,2,5).(1,2,5,6,7).(2,5,6,7)!-    .-          .-       !
        # 1 ! .3.2! .9.4!1. . ! !(7,8)  .-      .-      !(5,8)  .-          .-        !-    .(5,6)      .(5,6,7) !
        # 2 ! .9.5!3. . !2.4. ! !(1,7,8).-      .-      !-      .(1,6,7,8)  .{7,6}    !-    .-          .{7,6}   !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 3 !3.7. !6. .9! . .4! !-      .-      .(1,8)  !-      .(2,5,8)    .-        !(5,8).(1,2,5,8)  .-       !
        # 4 !5.2.9! . .1!6.7.3! !-      .-      .-      !(4,8)  .(4,8)      .-        !-    .-          .-       !
        # 5 !6. .4!7. .3! .9. ! !-      .(1,8)  .-      !-      .(2,5,8)    .-        !(5,8).-          .(1,2,5) !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 6 !9.5.7! . .8!3. . ! !-      .-      .-      !(1,2,4).(1,2,4,6)  .-        !-   .(1,2,6)    .(1,2,6)  !
        # 7 ! . .3!9. . !4. . ! !(1,8)  .(1,6,8).-      !-      .(1,2,5,6,7).(2,5,6,7)!-   .(1,2,5,6,8).(1,2,5,6)!
        # 8 !2.4. ! .3. !7. .9! !-      .-      .(1,6,8)!(1,5)  .-          .(5,6)    !-   .(1,5,6,8)  .-        !
        #   !----------------------------------------------------------------------------------------------------!
        #Arrange
        dut = self.create9x9TestSudokuNakedPairRowAndGroup()
        dut.FindPossibleCandidates()
        dut.SetSingleCandidatesAsnewNumber()
        dut.DoChange() # now the sudoku should like above
        row = 0 # First row holds two cells with a naked pair of candidates in column 1 and 2
        column = 2
        cellsWithAPair = dut.GetCellsWithAPairForRow(row)
        (cellsWithSamePair,pairsOfCandidates) = dut.GetCellsWithPairOfCandidates(cellsWithAPair)

        #Act
        cell = dut.Sudoku[row][column] 
        result = dut.RemoveCandiatesForPairFound( cellsWithSamePair, pairsOfCandidates, cell)

        #Assert
        self.assertTrue(len(result) == 0) # no message as no candidates are removed
        self.assertTrue(len(cell.Candidates) == 2)
        self.assertTrue(len(cell.NewCandidates) == 0)

    def testFindNakedPairsRowPositive(self):
        # Example from https://www.sudokuwiki.org/Naked_Candidates#NP
        # Two pairs in the first rows are marked with curly braces
        #   !----------------------------------------------------------------------------------------------------!
        # 0 !4. . ! . . !9.3.8! !-      .{1,6}  .{1,6}  !(1,2,5).(1,2,5,6,7).(2,5,6,7)!-    .-          .-       !
        # 1 ! .3.2! .9.4!1. . ! !(7,8)  .-      .-      !(5,8)  .-          .-        !-    .(5,6)      .(5,6,7) !
        # 2 ! .9.5!3. . !2.4. ! !(1,7,8).-      .-      !-      .(1,6,7,8)  .{7,6}    !-    .-          .{7,6}   !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 3 !3.7. !6. .9! . .4! !-      .-      .(1,8)  !-      .(2,5,8)    .-        !(5,8).(1,2,5,8)  .-       !
        # 4 !5.2.9! . .1!6.7.3! !-      .-      .-      !(4,8)  .(4,8)      .-        !-    .-          .-       !
        # 5 !6. .4!7. .3! .9. ! !-      .(1,8)  .-      !-      .(2,5,8)    .-        !(5,8).-          .(1,2,5) !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 6 !9.5.7! . .8!3. . ! !-      .-      .-      !(1,2,4).(1,2,4,6)  .-        !-   .(1,2,6)    .(1,2,6)  !
        # 7 ! . .3!9. . !4. . ! !(1,8)  .(1,6,8).-      !-      .(1,2,5,6,7).(2,5,6,7)!-   .(1,2,5,6,8).(1,2,5,6)!
        # 8 !2.4. ! .3. !7. .9! !-      .-      .(1,6,8)!(1,5)  .-          .(5,6)    !-   .(1,5,6,8)  .-        !
        #   !----------------------------------------------------------------------------------------------------!
        # The candidates for the first row should be like this after the acting
        #   ------------------- --------------------------------------------------------------------------
        # 0 !4. . ! . . !9.3.8! !-      .{1,6}  .{1,6}  !(2,5).(2,5,7).(2,5,7)!-    .-          .-       !

        # Arrange
        dut = self.create9x9TestSudokuNakedPairRowAndGroup()
        dut.FindPossibleCandidates()
        dut.SetSingleCandidatesAsnewNumber()
        dut.DoChange() # now the sudoku should like above

        # Act
        result = dut.FindNakedPairRow()

        # Assert by poking arond the sudoku for changes and no changes
        self.assertTrue(len(result) > 0)
        cell = dut.Sudoku[0][4]
        self.assertTrue(len(cell.Candidates) == 5)
        self.assertTrue(len(cell.NewCandidates) == 3)
        cell = dut.Sudoku[2][0]
        self.assertTrue(len(cell.Candidates) == 3)
        self.assertTrue(len(cell.NewCandidates) == 2)
        cell = dut.Sudoku[7][8]
        self.assertTrue(len(cell.Candidates) == 4)
        self.assertTrue(len(cell.NewCandidates) == 0)


    @unittest.skip("skipping testFindNakedPairsColumn")
    def testFindNakedPairsColumn(self):
        # Example from https://www.sudokuwiki.org/Naked_Candidates#NP
        # Two pairs in fourth colum are marked with curly braces
        #   ------------------- --------------------------------------------------------------------------------
        # 0 ! .8. ! .9. ! .3. ! !(1,4,6,7).-    .(5,6,7)!(1,2,4,5,7).-        .(1,2)  !(2,4,7).-.(2,4)!
        # 1 ! .3. ! . . ! .6.9! !(1,4,7)  .-    .(7,5)  !(1,2,4,5,7).(1,2,7,8).(1,2,8)!(2,4,7).-.-    !
        # 2 !9. .2! .6.6!1.5.8! !-        .(4,7).-      !(4,7)      .-        .-      !-      .-.-    !
        #   !=====!=====!=====! !=======================!=============================!===============!
        # 3 ! .2. !8. .4!5.9. ! !(6,7)    .-    .(6,7)  !-          .(1,3)    .-      !-      .-.(1,3)!
        # 4 !8.5.1!9. .7! .4.6! !-        .-    .-      !-          .(2,3)    .-      !(2,3)  .-.-    !
        # 5 !3.9.4!6. .5!8.7. ! !-        .-    .-      !-          .(1,2)    .-      !-      .-.(1,2)!
        #   !=====!=====!=====! !=======================!=============================!===============!
        # 6 !5.6.3! .4. !9.8.7! !-        .-    .-      !(1,2)      .-        .(1,2)  !-      .-.-    !
        # 7 !2. . ! . . ! .1.5! !-        .(4,7).(7,8,9)!{3,7}      .(3,7,8)  .(6,8,9)!(3,4,6).-.-    !
        # 8 ! .1. ! .5. ! .2. ! !(4,7)    .-    .(7,8,9)!{3,7}      .-        .(6,8,9)!(3,4,6).-.(4,3)!
        #   ------------------- -----------------------------------------------------------------------
        # Number 7 is removed from candidates of cells in column 3 in row 0, 1, 2         

        # Arrange
        dut = self.create9x9TestSudoku()
        dut.FindPossibleCandidates()
        dut.SetSingleCandidatesAsnewNumber()
        dut.DoChange() # now the sudoku should like above

        # Act
        candidatesrow0col3Before = dut.sudoku[0][3].Candidates
        candidatesrow1col3Before = dut.sudoku[1][3].Candidates
        candidatesrow2col3Before = dut.sudoku[2][3].Candidates
        dut.FindNakedPairsColumn()
        candidatesrow0col3After = dut.sudoku[0][3].NewCandidates
        candidatesrow1col3After = dut.sudoku[1][3].NewCandidates
        candidatesrow2col3After = dut.sudoku[2][3].NewCandidates

        # Assert
        self.assertTrue(7 in candidatesrow0col3Before)
        # Assert that the list of candidates holds 5 candidates before
        self.assertTrue(len(candidatesrow0col3Before) == 5)
        self.assertTrue(7 in candidatesrow1col3Before)
        self.assertTrue(7 in candidatesrow2col3Before)
        self.assertFalse(7 in candidatesrow0col3After)
        self.assertFalse(7 in candidatesrow1col3After)
        self.assertFalse(7 in candidatesrow2col3After)
        # Assert that the list of new candidates holds 4 candidates after
        self.assertTrue(len(candidatesrow0col3After) == 4)

    @unittest.skip("skipping testFindNakedPairsGroup")
    def testFindNakedPairsGroup(self):
        # Example from https://www.sudokuwiki.org/Naked_Candidates#NP
        # Two pairs in the group row 6-8 and column 0-3 
        #   ------------------- --------------------------------------------------------------------------------
        # 0 ! .8. ! .9. ! .3. ! !(1,4,6,7).-    .(5,6,7)!(1,2,4,5,7).-        .(1,2)  !(2,4,7).-.(2,4)!
        # 1 ! .3. ! . . ! .6.9! !(1,4,7)  .-    .(7,5)  !(1,2,4,5,7).(1,2,7,8).(1,2,8)!(2,4,7).-.-    !
        # 2 !9. .2! .6.3!1.5.8! !-        .(4,7).-      !(4,7)      .-        .-      !-      .-.-    !
        #   !=====!=====!=====! !=======================!=============================!===============!
        # 3 ! .2. !8. .4!5.9. ! !(6,7)    .-    .(6,7)  !-          .(1,3)    .-      !-      .-.(1,3)!
        # 4 !8.5.1!9. .7! .4.6! !-        .-    .-      !-          .(2,3)    .-      !(2,3)  .-.-    !
        # 5 !3.9.4!6. .5!8.7. ! !-        .-    .-      !-          .(1,2)    .-      !-      .-.(1,2)!
        #   !=====!=====!=====! !=======================!=============================!===============!
        # 6 !5.6.3! .4. !9.8.7! !-      .-      .-      !(1,2)      .-        .(1,2)  !-      .-.-    !
        # 7 !2. . ! . . ! .1.5! !-      .{4,7}  .(7,8,9)!(3,7)      .(3,7,8)  .(6,8,9)!(3,4,6).-.-    !
        # 8 ! .1. ! .5. ! .2. ! !{4,7}  .-      .(7,8,9)!(3,7)      .-        .(6,8,9)!(3,4,6).-.(4,3)!
        #   ------------------- -----------------------------------------------------------------------
        #
        # Number 7 in the lower left group is removed from column 2 candidates in row 7 and 8, where
        # the pairs {4,7} in cell 7,1 and 8,0 eliminates the candidate number 7:
        # 7 !2. . ! . . ! .1.5! !-      .{4,7}  .(8,9) !
        # 8 ! .1. ! .5. ! .2. ! !{4,7}  .-      .(8,9) !

        # Arrange
        dut = self.create9x9TestSudoku()
        dut.FindPossibleCandidates()
        dut.SetSingleCandidatesAsnewNumber()
        dut.DoChange() # now the sudoku should like above

        # Act
        candidatesrow7col2Before = dut.sudoku[7][2].Candidates
        candidatesrow8col2Before = dut.sudoku[8][2].Candidates
        dut.FindNakedPairsGroup()
        candidatesrow7col2After = dut.sudoku[7][2].NewCandidates
        candidatesrow8col2After = dut.sudoku[8][2].NewCandidates

        # Assert
        self.assertTrue(7 in candidatesrow7col2Before)
        # Assert that the list of candidates holds 3 candidates before
        self.assertTrue(len(candidatesrow7col2Before) == 3)
        self.assertTrue(7 in candidatesrow7col2Before)
        self.assertFalse(7 in candidatesrow7col2After)
        self.assertFalse(7 in candidatesrow7col2After)
        # Assert that the list of new candidates holds 2 candidates after
        self.assertTrue(len(candidatesrow7col2After) == 2)

    def testFindHiddenSingleRowPositive(self):
        #   --------------------------------------------------------------------------------------------!
        # 0 ! .8. ! .9. ! .3. ! !(1,4,6,7).-        .(5,6,7)!(1,2,4,5,7).-      .(1,2)!(2,4,7).-.(2,4)  !
        # 1 ! .3. ! . .8! .6.9! !(1,4,7)  .-        .(5,7)  !(1,2,4,5,7).(1,2,7).-    !(2,4,7).-.-      !
        # 2 !9. .2! .6.3!1.5.8! ! -       .(4,7)    .-      !(4,7)      .-      .-    !-      .-.-      !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 3 ! .2. !8. .4!5.9. ! !(7,6)    .-        .(7,6)  !-          .(1,3)  .-    !-      .-.(1,3)  !
        # 4 !8.5.1!9. .7! .4.6! !-        .-        .-      !-          .(2,3)  .-    !(2,3)  .-.-      !
        # 5 !3.9.4!6. .5!8.7. ! !-        .-        .-      !-          .(1,2)  .-    !(5,8)  .-.(1,2)  !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 6 !5.6.3! .4. !9.8.7! !-        .-        .-      !(1,2)      .-      .(1,2)!-      .-.-      !
        # 7 !2. . ! . . ! .1.5! !-        .(4,7)    .(7,8,9)!(3,7)      .(3,7,8).(6,9)!(4,6,3).-.-      !
        # 8 ! .1. ! .5. ! .2. ! !(4,7)    .-        .(7,8,9)!(7,3)      .-      .(6,9)!(4,6,3).-.(4,3)  !
        #   ------------------- ------------------------------------------------------------------------!
        
        # Arrange
        dut = self.create9x9TestSudoku()
        dut.FindPossibleCandidates()
        dut.DoChange() # now the sudoku should look like above with candidates for each cell
        
        # Act
        result = dut.FindHiddenSingleRow(8,2,8) # in cell 8, 2 is number 8 unique in the row

        # Assert
        self.assertTrue(result)

    def testFindHiddenSingleRowNegative(self):
        #   --------------------------------------------------------------------------------------------!
        # 0 ! .8. ! .9. ! .3. ! !(1,4,6,7).-        .(5,6,7)!(1,2,4,5,7).-      .(1,2)!(2,4,7).-.(2,4)  !
        # 1 ! .3. ! . .8! .6.9! !(1,4,7)  .-        .(5,7)  !(1,2,4,5,7).(1,2,7).-    !(2,4,7).-.-      !
        # 2 !9. .2! .6.3!1.5.8! ! -       .(4,7)    .-      !(4,7)      .-      .-    !-      .-.-      !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 3 ! .2. !8. .4!5.9. ! !(7,6)    .-        .(7,6)  !-          .(1,3)  .-    !-      .-.(1,3)  !
        # 4 !8.5.1!9. .7! .4.6! !-        .-        .-      !-          .(2,3)  .-    !(2,3)  .-.-      !
        # 5 !3.9.4!6. .5!8.7. ! !-        .-        .-      !-          .(1,2)  .-    !(5,8)  .-.(1,2)  !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 6 !5.6.3! .4. !9.8.7! !-        .-        .-      !(1,2)      .-      .(1,2)!-      .-.-      !
        # 7 !2. . ! . . ! .1.5! !-        .(4,7)    .(7,8,9)!(3,7)      .(3,7,8).(6,9)!(4,6,3).-.-      !
        # 8 ! .1. ! .5. ! .2. ! !(4,7)    .-        .(7,8,9)!(7,3)      .-      .(6,9)!(4,6,3).-.(4,3)  !
        #   ------------------- ------------------------------------------------------------------------!
        
        # Arrange
        dut = self.create9x9TestSudoku()
        dut.FindPossibleCandidates()
        dut.DoChange() # now the sudoku should look like above with candidates for each cell
        
        # Act       
        result = dut.FindHiddenSingleRow(7,2,8) # in cell 7,2 is number 8 not unique in the row

        # Assert
        self.assertFalse(result)

    def testFindHiddenSingleColumnPositive(self):
        #   --------------------------------------------------------------------------------------------!
        # 0 ! .8. ! .9. ! .3. ! !(1,4,6,7).-        .(5,6,7)!(1,2,4,5,7).-      .(1,2)!(2,4,7).-.(2,4)  !
        # 1 ! .3. ! . .8! .6.9! !(1,4,7)  .-        .(5,7)  !(1,2,4,5,7).(1,2,7).-    !(2,4,7).-.-      !
        # 2 !9. .2! .6.3!1.5.8! ! -       .(4,7)    .-      !(4,7)      .-      .-    !-      .-.-      !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 3 ! .2. !8. .4!5.9. ! !(7,6)    .-        .(7,6)  !-          .(1,3)  .-    !-      .-.(1,3)  !
        # 4 !8.5.1!9. .7! .4.6! !-        .-        .-      !-          .(2,3)  .-    !(2,3)  .-.-      !
        # 5 !3.9.4!6. .5!8.7. ! !-        .-        .-      !-          .(1,2)  .-    !(5,8)  .-.(1,2)  !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 6 !5.6.3! .4. !9.8.7! !-        .-        .-      !(1,2)      .-      .(1,2)!-      .-.-      !
        # 7 !2. . ! . . ! .1.5! !-        .(4,7)    .(7,8,9)!(3,7)      .(3,7,8).(6,9)!(4,6,3).-.-      !
        # 8 ! .1. ! .5. ! .2. ! !(4,7)    .-        .(7,8,9)!(7,3)      .-      .(6,9)!(4,6,3).-.(4,3)  !
        #   ------------------- ------------------------------------------------------------------------!
        
        # Arrange
        dut = self.create9x9TestSudoku()
        dut.FindPossibleCandidates()
        dut.DoChange() # now the sudoku should look like above with candidates for each cell
        
        # Act       
        result = dut.FindHiddenSingleColumn(7, 4, 8) # in cell 7, 4 is number 8 unique in the column

        # Assert
        self.assertTrue(result)

    def testFindHiddenSingleColumnNegative(self):
        #   --------------------------------------------------------------------------------------------!
        # 0 ! .8. ! .9. ! .3. ! !(1,4,6,7).-        .(5,6,7)!(1,2,4,5,7).-      .(1,2)!(2,4,7).-.(2,4)  !
        # 1 ! .3. ! . .8! .6.9! !(1,4,7)  .-        .(5,7)  !(1,2,4,5,7).(1,2,7).-    !(2,4,7).-.-      !
        # 2 !9. .2! .6.3!1.5.8! ! -       .(4,7)    .-      !(4,7)      .-      .-    !-      .-.-      !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 3 ! .2. !8. .4!5.9. ! !(7,6)    .-        .(7,6)  !-          .(1,3)  .-    !-      .-.(1,3)  !
        # 4 !8.5.1!9. .7! .4.6! !-        .-        .-      !-          .(2,3)  .-    !(2,3)  .-.-      !
        # 5 !3.9.4!6. .5!8.7. ! !-        .-        .-      !-          .(1,2)  .-    !(5,8)  .-.(1,2)  !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 6 !5.6.3! .4. !9.8.7! !-        .-        .-      !(1,2)      .-      .(1,2)!-      .-.-      !
        # 7 !2. . ! . . ! .1.5! !-        .(4,7)    .(7,8,9)!(3,7)      .(3,7,8).(6,9)!(4,6,3).-.-      !
        # 8 ! .1. ! .5. ! .2. ! !(4,7)    .-        .(7,8,9)!(7,3)      .-      .(6,9)!(4,6,3).-.(4,3)  !
        #   ------------------- ------------------------------------------------------------------------!
        
        # Arrange
        dut = self.create9x9TestSudoku()
        dut.FindPossibleCandidates()
        dut.DoChange() # now the sudoku should look like above with candidates for each cell
        
        # Act       
        result = dut.FindHiddenSingleColumn(0,0,4) # in cell 0,0 is number 4 not unique in the column

        # Assert
        self.assertFalse(result)

    def testFindHiddenSingleGroupPositive(self):
        #   --------------------------------------------------------------------------------------------!
        # 0 ! .8. ! .9. ! .3. ! !(1,4,6,7).-        .(5,6,7)!(1,2,4,5,7).-      .(1,2)!(2,4,7).-.(2,4)  !
        # 1 ! .3. ! . .8! .6.9! !(1,4,7)  .-        .(5,7)  !(1,2,4,5,7).(1,2,7).-    !(2,4,7).-.-      !
        # 2 !9. .2! .6.3!1.5.8! ! -       .(4,7)    .-      !(4,7)      .-      .-    !-      .-.-      !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 3 ! .2. !8. .4!5.9. ! !(7,6)    .-        .(7,6)  !-          .(1,3)  .-    !-      .-.(1,3)  !
        # 4 !8.5.1!9. .7! .4.6! !-        .-        .-      !-          .(2,3)  .-    !(2,3)  .-.-      !
        # 5 !3.9.4!6. .5!8.7. ! !-        .-        .-      !-          .(1,2)  .-    !(5,8)  .-.(1,2)  !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 6 !5.6.3! .4. !9.8.7! !-        .-        .-      !(1,2)      .-      .(1,2)!-      .-.-      !
        # 7 !2. . ! . . ! .1.5! !-        .(4,7)    .(7,8,9)!(3,7)      .(3,7,8).(6,9)!(4,6,3).-.-      !
        # 8 ! .1. ! .5. ! .2. ! !(4,7)    .-        .(7,8,9)!(7,3)      .-      .(6,9)!(4,6,3).-.(4,3)  !
        #   ------------------- ------------------------------------------------------------------------!
        
        # Arrange
        dut = self.create9x9TestSudoku()
        dut.FindPossibleCandidates()
        dut.DoChange() # now the sudoku should look like above with candidates for each cell
        groupIx = dut.Sudoku[7][4].Group
        group=dut.Groups[groupIx]
        
        # Act       
        result = dut.FindHiddenSingleGroup(7, 4, group, 8) # in cell 7, 4 is number 8 unique in the group

        # Assert
        self.assertTrue(result)

    def testFindHiddenSingleGroupNegative(self):
        #   --------------------------------------------------------------------------------------------!
        # 0 ! .8. ! .9. ! .3. ! !(1,4,6,7).-        .(5,6,7)!(1,2,4,5,7).-      .(1,2)!(2,4,7).-.(2,4)  !
        # 1 ! .3. ! . .8! .6.9! !(1,4,7)  .-        .(5,7)  !(1,2,4,5,7).(1,2,7).-    !(2,4,7).-.-      !
        # 2 !9. .2! .6.3!1.5.8! ! -       .(4,7)    .-      !(4,7)      .-      .-    !-      .-.-      !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 3 ! .2. !8. .4!5.9. ! !(7,6)    .-        .(7,6)  !-          .(1,3)  .-    !-      .-.(1,3)  !
        # 4 !8.5.1!9. .7! .4.6! !-        .-        .-      !-          .(2,3)  .-    !(2,3)  .-.-      !
        # 5 !3.9.4!6. .5!8.7. ! !-        .-        .-      !-          .(1,2)  .-    !(5,8)  .-.(1,2)  !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 6 !5.6.3! .4. !9.8.7! !-        .-        .-      !(1,2)      .-      .(1,2)!-      .-.-      !
        # 7 !2. . ! . . ! .1.5! !-        .(4,7)    .(7,8,9)!(3,7)      .(3,7,8).(6,9)!(4,6,3).-.-      !
        # 8 ! .1. ! .5. ! .2. ! !(4,7)    .-        .(7,8,9)!(7,3)      .-      .(6,9)!(4,6,3).-.(4,3)  !
        #   ------------------- ------------------------------------------------------------------------!
        
        # Arrange
        dut = self.create9x9TestSudoku()
        dut.FindPossibleCandidates()
        dut.DoChange() # now the sudoku should look like above with candidates for each cell
        groupIx = dut.Sudoku[0][0].Group
        group=dut.Groups[groupIx]
        
        # Act       
        result = dut.FindHiddenSingleGroup(0, 0, group, 7) # in cell 0,2 is number 7 not unique in the group

        # Assert
        self.assertFalse(result)

    def testFindHiddenSingleForCellPositive(self):
        #   --------------------------------------------------------------------------------------------!
        # 0 ! .8. ! .9. ! .3. ! !(1,4,6,7).-        .(5,6,7)!(1,2,4,5,7).-      .(1,2)!(2,4,7).-.(2,4)  !
        # 1 ! .3. ! . .8! .6.9! !(1,4,7)  .-        .(5,7)  !(1,2,4,5,7).(1,2,7).-    !(2,4,7).-.-      !
        # 2 !9. .2! .6.3!1.5.8! ! -       .(4,7)    .-      !(4,7)      .-      .-    !-      .-.-      !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 3 ! .2. !8. .4!5.9. ! !(7,6)    .-        .(7,6)  !-          .(1,3)  .-    !-      .-.(1,3)  !
        # 4 !8.5.1!9. .7! .4.6! !-        .-        .-      !-          .(2,3)  .-    !(2,3)  .-.-      !
        # 5 !3.9.4!6. .5!8.7. ! !-        .-        .-      !-          .(1,2)  .-    !(5,8)  .-.(1,2)  !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 6 !5.6.3! .4. !9.8.7! !-        .-        .-      !(1,2)      .-      .(1,2)!-      .-.-      !
        # 7 !2. . ! . . ! .1.5! !-        .(4,7)    .(7,8,9)!(3,7)      .(3,7,8).(6,9)!(4,6,3).-.-      !
        # 8 ! .1. ! .5. ! .2. ! !(4,7)    .-        .(7,8,9)!(7,3)      .-      .(6,9)!(4,6,3).-.(4,3)  !
        #   ------------------- ------------------------------------------------------------------------!
        
        # Arrange
        dut = self.create9x9TestSudoku()
        dut.FindPossibleCandidates()
        dut.DoChange() # now the sudoku should look like above with candidates for each cell
        cell=dut.Sudoku[7][4]
        
        # Act
        dut.FindHiddenSingleForCell(cell) # in cell 7, 4 is number 8 unique in the column

        # Assert
        self.assertTrue(len(cell.Candidates) == 3)
        self.assertTrue(len(cell.NewCandidates) == 1)
        self.assertIn(8, cell.Candidates)
        self.assertIn(8, cell.NewCandidates)
        self.assertNotIn(7, cell.NewCandidates)

    def testFindHiddenSingleForCellNegative(self):
        #   --------------------------------------------------------------------------------------------!
        # 0 ! .8. ! .9. ! .3. ! !(1,4,6,7).-        .(5,6,7)!(1,2,4,5,7).-      .(1,2)!(2,4,7).-.(2,4)  !
        # 1 ! .3. ! . .8! .6.9! !(1,4,7)  .-        .(5,7)  !(1,2,4,5,7).(1,2,7).-    !(2,4,7).-.-      !
        # 2 !9. .2! .6.3!1.5.8! ! -       .(4,7)    .-      !(4,7)      .-      .-    !-      .-.-      !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 3 ! .2. !8. .4!5.9. ! !(7,6)    .-        .(7,6)  !-          .(1,3)  .-    !-      .-.(1,3)  !
        # 4 !8.5.1!9. .7! .4.6! !-        .-        .-      !-          .(2,3)  .-    !(2,3)  .-.-      !
        # 5 !3.9.4!6. .5!8.7. ! !-        .-        .-      !-          .(1,2)  .-    !(5,8)  .-.(1,2)  !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 6 !5.6.3! .4. !9.8.7! !-        .-        .-      !(1,2)      .-      .(1,2)!-      .-.-      !
        # 7 !2. . ! . . ! .1.5! !-        .(4,7)    .(7,8,9)!(3,7)      .(3,7,8).(6,9)!(4,6,3).-.-      !
        # 8 ! .1. ! .5. ! .2. ! !(4,7)    .-        .(7,8,9)!(7,3)      .-      .(6,9)!(4,6,3).-.(4,3)  !
        #   ------------------- ------------------------------------------------------------------------!
        
        # Arrange
        dut = self.create9x9TestSudoku()
        dut.FindPossibleCandidates()
        dut.DoChange() # now the sudoku should look like above with candidates for each cell
        cell=dut.Sudoku[2][1]
        
        # Act
        candidatesBefore = cell.Candidates.copy()
        dut.FindHiddenSingleForCell(cell) # in cell 2, 1 is no unique number
        candidatesAfter = cell.Candidates.copy()

        # Assert
        self.assertTrue(len(candidatesBefore) == 2)
        self.assertTrue(len(candidatesAfter) == 2)
        self.assertIn(4,candidatesBefore)
        self.assertIn(7,candidatesBefore)
        self.assertIn(4,candidatesAfter)
        self.assertIn(7,candidatesAfter)

    def create9x9TestSudokuNakedPairRowAndGroup(self):
        #   !----------------------------------------------------------------------------------------------------!
        # 0 !4. . ! . . !9.3.8! !-      .{1,6}  .{1,6}  !(1,2,5).(1,2,5,6,7).(2,5,6,7)!-    .-          .-       !
        # 1 ! .3.2! .9.4!1. . ! !(7,8)  .-      .-      !(5,8)  .-          .-        !-    .(5,6)      .(5,6,7) !
        # 2 ! .9.5!3. . !2.4. ! !(1,7,8).-      .-      !-      .(1,6,7,8)  .{7,6}    !-    .-          .{7,6}   !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 3 !3.7. !6. .9! . .4! !-      .-      .(1,8)  !-      .(2,5,8)    .-        !(5,8).(1,2,5,8)  .-       !
        # 4 !5.2.9! . .1!6.7.3! !-      .-      .-      !(4,8)  .(4,8)      .-        !-    .-          .-       !
        # 5 !6. .4!7. .3! .9. ! !-      .(1,8)  .-      !-      .(2,5,8)    .-        !(5,8).-          .(1,2,5) !
        #   !=====!=====!=====! !=======================!=============================!==========================!
        # 6 !9.5.7! . .8!3. . ! !-      .-      .-      !(1,2,4).(1,2,4,6)  .-        !-   .(1,2,6)    .(1,2,6)  !
        # 7 ! . .3!9. . !4. . ! !(1,8)  .(1,6,8).-      !-      .(1,2,5,6,7).(2,5,6,7)!-   .(1,2,5,6,8).(1,2,5,6)!
        # 8 !2.4. ! .3. !7. .9! !-      .-      .(1,6,8)!(1,5)  .-          .(5,6)    !-   .(1,5,6,8)  .-        !
        #   !----------------------------------------------------------------------------------------------------!

        sudoku= NormalSudoku( 9)
        sudoku.SetRow(0, [ 4,0,0, 0,0,0, 9,3,8 ])
        sudoku.SetRow(1, [ 0,3,2, 0,9,4, 1,0,0 ])
        sudoku.SetRow(2, [ 0,9,5, 3,0,0, 2,4,0 ])

        sudoku.SetRow(3, [ 3,7,0, 6,0,9, 0,0,4 ])
        sudoku.SetRow(4, [ 5,2,9, 0,0,1, 6,7,3 ])
        sudoku.SetRow(5, [ 6,0,4, 7,0,3, 0,9,0 ])

        sudoku.SetRow(6, [ 9,5,7, 0,0,8, 3,0,0 ])
        sudoku.SetRow(7, [ 0,0,3, 9,0,0, 4,0,0 ])
        sudoku.SetRow(8, [ 2,4,0, 0,3,0, 7,0,9 ])

        sudoku.DoChange()
        return sudoku

    def create4x4TestSudoku(self, dimension):
        # 4x4 sudoku for test
        #    Sudoku     Candidates  
        #    0 1 2 3    0
        #   ---------  -----------------------------------------
        # 0 ! . !3. !  !(1,2,3,4).(1,2,3,4)!-        .(1,2,3,4)!
        # 1 !4. ! . !  !-        .(1,2,3,4)!(1,2,3,4).(1,2,3,4)!
        #   !-.-!-.-!  !---------.---------!---------.---------! 
        # 2 ! . ! .1!  !(1,2,3,4)!(1,2,3,4)!(1,2,3,4).-        !
        # 3 ! .4! . !  !(1,2,3,4)!-        !(1,2,3,4).(1,2,3,4)!
        #   ---------  -----------------------------------------
        sudoku= NormalSudoku(dimension)
        sudoku.Set( 0, 2, 3,True)
        sudoku.Set( 1, 0, 4,True)
        sudoku.Set( 2, 3, 1,True)
        sudoku.Set( 3, 1, 4,True)
        sudoku.DoChange()
        return sudoku
    
    def create9x9TestSudoku(self):
        #   --------------------------------------------------------------------------------------------!
        # 0 ! .8. ! .9. ! .3. ! !(1,4,6,7).-        .(5,6,7)!(1,2,4,5,7).-      .(1,2)!(2,4,7).-.(2,4)  !
        # 1 ! .3. ! . .8! .6.9! !(1,4,7)  .-        .(5,7)  !(1,2,4,5,7).(1,2,7).-    !(2,4,7).-.-      !
        # 2 !9. .2! .6.3!1.5.8! ! -       .(4,7)    .-      !(4,7)      .-      .-    !-      .-.-      !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 3 ! .2. !8. .4!5.9. ! !(7,6)    .-        .(7,6)  !-          .(1,3)  .-    !-      .-.(1,3)  !
        # 4 !8.5.1!9. .7! .4.6! !-        .-        .-      !-          .(2,3)  .-    !(2,3)  .-.-      !
        # 5 !3.9.4!6. .5!8.7. ! !-        .-        .-      !-          .(1,2)  .-    !(5,8)  .-.(1,2)  !
        #   !=====!=====!=====! !===========================!=========================!=================!
        # 6 !5.6.3! .4. !9.8.7! !-        .-        .-      !(1,2)      .-      .(1,2)!-      .-.-      !
        # 7 !2. . ! . . ! .1.5! !-        .(4,7)    .(7,8,9)!(3,7)      .(3,7,8).(6,9)!(4,6,3).-.-      !
        # 8 ! .1. ! .5. ! .2. ! !(4,7)    .-        .(7,8,9)!(7,3)      .-      .(6,9)!(4,6,3).-.(4,3)  !
        #   ------------------- ------------------------------------------------------------------------!
        sudoku= NormalSudoku(9)
        sudoku.SetRow(0, [ 0,8,0, 0,9,0, 0,3,0 ])
        sudoku.SetRow(1, [ 0,3,0, 0,0,8, 0,6,9 ])
        sudoku.SetRow(2, [ 9,0,2, 0,6,3, 1,5,8 ])

        sudoku.SetRow(3, [ 0,2,0, 8,0,4, 5,9,0 ])
        sudoku.SetRow(4, [ 8,5,1, 9,0,7, 0,4,6 ])
        sudoku.SetRow(5, [ 3,9,4, 6,0,5, 8,7,0 ])

        sudoku.SetRow(6, [ 5,6,3, 0,4,0, 9,8,7 ])
        sudoku.SetRow(7, [ 2,0,0, 0,0,0, 0,1,5 ])
        sudoku.SetRow(8, [ 0,1,0, 0,5,0, 0,2,0 ])
        sudoku.DoChange()
        return sudoku