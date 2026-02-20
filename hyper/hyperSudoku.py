from basesudoku.basesudoku import BaseSudoku
from basesudoku.basecell import BaseCell
import math

class HyperSudoku(BaseSudoku):   
    def __init__(self, dimension):

        super().__init__(dimension, self.createCell, "Hyper")

    def calculateGroups(self, row, column):
        # Groups 0-8, a-d, u-y, z
        # A cell belongs to two groups, 0-8 and a letter group a-d, u-y or z.
        # 4 groups a-d are hyper windows layered over the normal sudoku. The groups
        # are squares with upper left corner and lower rigth corner as follows:
        #  a: 1,1 - 3,3; b: 1,5 - 3,7; c: 5,1 - 7,3; d: 5,5 - 7,7
        # Beside the hyper windows are the groups u-v as follows:
        # Row groups u: 0,1 - 0,3; 4,1 - 4,3; 7,1 - 7,3 and v: 0,5 - 0,7; 4,5 - 4,7; 7,5 - 7,7
        # Column groups x: 1,0 - 3.0; 1,4 - 3,4; 1,8 - 3,8 and y: 5,0 - 7.0; 5,4 - 7,4; 5,8 - 7,8
        # Corner-middle group z: 0,0; 0,4; 0,8; 4,0; 4,4; 4,8; 8,0; 8,4; 8,8
        # The groups are shown below.
        #   -0--1--2--3--4--5--6--7--8--
        # 0 !0z.0u.0u!1u.1z.1v!2v.2v.2z!
        # 1 !0x.0a.0a!1a.1x.1b!2b.2b.2x!
        # 2 !0x.0a.0a!1a.1x.1b!2b.2b.2x!
        #   !========!========!========!
        # 3 !3x.3a.3a!4a.4x.4b!5b.5b.5x!
        # 4 !3z.3u.3u!4u.4z.4v!5v.5v.5z!
        # 5 !3y.3c.3c!4c.4y.4d!5d.5d.5y!
        #   !========!========!========!
        # 6 !6y.6c.6c!7c.7y.7d!8d.8d.8y!
        # 7 !6y.6c.6c!7c.7y.7d!8d.8d.8y!
        # 8 !6z.6u.6u!7u.7z.7v!8v.8v.8z!
        #   ----------------------------
        # Note that in the code a=9, b=10, ... d=12, u=13, ... y=16 and z=17
        # Group rules
        # 0-8 groups: (row//rho)*rho + (column//rho)
        # a group (9): ((row-1)//rho) + ((column-1)//rho) == 0 
        # b group (10): ((row-1)//rho) + ((column-5)//rho) == 0
        # c group (11): ((row-5)//rho) + ((column-1)//rho) == 0
        # d group (12): ((row-5)//rho) + ((column-5)//rho) == 0
        # u group (13): ((row-1)//rho)  + (column % 4) == 0 
        # v group (14): ((row-5)//rho)  + (column % 4) == 0 
        # x group (15): (row % 4) + ((column-1)//rho) == 0 
        # x group (16): (row % 4) + ((column-5)//rho) == 0 
        # Corner-middle group z (17): row % 4 == 0 and column % 4 == 0 
        rho = round(math.sqrt(self.dimension))
        result = []
        result.append((row//rho)*rho + (column//rho))
        if ((row-1)//rho) + ((column-1)//rho) == 0:
            # a group (9)
            result.append(9)
        elif ((row-1)//rho) + ((column-5)//rho) == 0:
            # b group (10)
            result.append(10)
        elif ((row-5)//rho) + ((column-1)//rho) == 0:
            # c group (11)
            result.append(11)
        elif ((row-5)//rho) + ((column-5)//rho) == 0:
            # d group (12)
            result.append(12)
        elif ((row-1)//rho)  + (column % 4) == 0:
            # u group (13)
            result.append(13)
        elif ((row-5)//rho)  + (column % 4) == 0:
            # v group (14): 
            result.append(14)
        elif (row % 4) + ((column-1)//rho) == 0:
            # x group (15): 
            result.append(15)
        elif (row % 4) + ((column-5)//rho) == 0:
            # x group (16): 
            result.append(16)
        elif row % 4 == 0 and column % 4 == 0:
            # Corner-middle group z (17): 
            result.append(17)
        return result

    def createCell(self, dim, row, column):        
        groups = self.calculateGroups(row, column)
        cell = BaseCell( dim, row, column, groups)
        return cell    
