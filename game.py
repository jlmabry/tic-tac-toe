# things needed:
    # make a move #DONE
    # return all available spots #DONE
    # return the winning moves for either x or o #DONE 
    # make player make a random choice from all available moves #DONE
    # make a player pick x or o at the beginning of the game #DONE
    # make a move (player) #DONE
    # make player move to winning move if available #DONE
    # if winning move is played, player wins #DONE
    # write code that:
        # creates a 3x3 board that accepts x and o values
        # instantiates two players and has them play while the board is not full or no player has one

import random
import sys
sys.setrecursionlimit(20000)

class Board():
    
    # make a board of size nxm
    # cells can only have values listed in alphabet, or default
    def __init__(self, n, m, alphabet, empty):
        self.__n = n
        self.__m = m
        self.__alphabet = alphabet
        self.__empty=empty
        self.__moves = 0
        # make an nxm grid of None values
        self.grid = [[self.__empty for i in range(m)] for j in range(n)]
              
    def set(self, x, y, v):
        # rules to set a grid value:
        # 1a) x and y must be within range of board dimensions
        # 1b) x and y must be actual integer values
        # 2) existing value in grid must not be previously set
        # 3) value set must be in alphabet
        
        # function to set an x,y cell to a value in alphabet
        if self.is_onboard(x,y)\
            and self.is_coordinate(x,y)\
            and self.is_coordinate(x,y)\
            and (self.is_alphabet(v) or v == self.__empty)\
            and self.is_available(x,y):  
                  self.grid[x][y] = v
                  
        # even an unsuccesful move counts
        self.__moves += 1
                  
    def wipe(self):
        for i in range(self.__n):
            for j in range(self.__m):
                set(i,j, self.__empty)
        
    def is_onboard(self,x,y):
        onboard=False
        if x in range(self.__n) and y in range(self.__m):
            onboard=True
        return onboard

    def is_coordinate(self,x,y):
        coordinate=False
        if type(x) == int and type(y) == int:
            coordinate = True
        return coordinate
    
    def is_alphabet(self,v):
        in_alphabet = False
        if v in self.__alphabet:
            in_alphabet = True
        return in_alphabet

    def is_available(self,x,y):
        available = False
        if self.grid[x][y] not in self.__alphabet:
            available = True
        return available
        
    def get(self, x, y):
        # function to get an x,y cell's value
        return self.grid[x][y]
    
    def get_dimension(self,axis="X"):
        if axis=="X":
            return(self.__n)
        else:
            return(self.__m)
    
    def get_alphabet(self):
        return self.__alphabet
        
    def __str__(self):
        # create a nice visualization of the board
        s = "Board (" + str(self.__moves) +")\n" +\
            "\n".join([" ".join([self.grid[i][j] for i in range(self.__m)]) for j in range(self.__n)]) + "\n"
        return s
    def winningmoves(self):
        winning_moves = []
        for i in range(self.__n):
            for j in range(self.__m):
                if self.is_available(i,j):
                    #%% Checking the tops and bottoms for winning moves
                    # checking down if there is a winning move from the top
                    if (j == 0):
                        try:
                            if (not self.is_available(i, j+1)) and (not self.is_available(i,j+2)) \
                                and (self.get(i,j+1) == self.get(i,j+2)):
                                winning_moves.append([i,j, self.get(i,j+1)])
                        except:
                            print("No spot here")
                    # checking up and down if there is a winning move from the middle
                    if (j == 1):
                        try:
                            if (not self.is_available(i, j-1)) and (not self.is_available(i,j+1)) \
                                (self.get(i,j-1) == self.get(i,j+1)):
                                winning_moves.append([i,j, self.get(i,j-1)])
                        except:
                            print("No spot here")
                    # checking up if there is a winning spot from the bottom
                    if (j == 2):
                        try:
                            if (not self.is_available(i, j-1)) and (not self.is_available(i,j-2)) \
                                and (self.get(i,j-1) == self.get(i,j-2)):
                                winning_moves.append([i,j,self.get(i,j-1)])
                        except:
                            print("No spot here")
                    #%% Checking lefts and rights for winning moves
                    # checking right if there is a winning move from the left
                    if (i == 0):
                        try:
                            if (not self.is_available(i, j+1)) and (not self.is_available(i,j+2)) \
                                and (self.get(i,j+1) == self.get(i,j+2)):
                                winning_moves.append([i,j, self.get(i,j+1)])
                        except:
                            print("No spot here")
                    # checking left and right if there is a winning move from the middle
                    if (i == 1):
                        try:
                            if (not self.is_available(i+1, j)) and (not self.is_available(i-1,j)) \
                                (self.get(i+1,j) == self.get(i-1,j)):
                                winning_moves.append([i,j, self.get(i+1,j)])
                        except:
                            print("No spot here")
                    # checking left if there is a winning move from the right
                    if (i==2):
                        try:
                            if (not self.is_available(i, j-1)) and (not self.is_available(i,j-2)) \
                                and (self.get(i,j-1) == self.get(i,j-2)):
                                winning_moves.append([i,j, self.get(i,j-1)])
                        except:
                            print("No spot here")
                    #%% Checking diagonals from the middle
                    # check diagonal up and right & down and left from middle
                    if (i==1 and j==1):
                        try:
                            if (not self.is_available(i+1,j-1)) and (not self.is_available(i-1,j+1)) \
                            and (self.get(i+1,j-1) == self.get(i-1,j+1)):
                                winning_moves.append([i,j,self.get(i+1,j-1)])
                        except:
                            print("No spot here")
                    # check diagonal up and left & down and right from middle
                    
                        try:
                            if (not self.is_available(i-1,j-1)) and (not self.is_available(i+1, j+1)) \
                                and (self.get(i-1,j-1) == self.get(i+1,j+1)):
                                winning_moves.append([i,j, self.get(i-1,j-1)])
                        except:
                            print("No spot here")
                    #%% Checking diagonals from the left top and bottom
                    if (i==0 and j==0):
                        try:
                            if (not self.is_available(i+1,j+1)) and (not self.is_available(i+2,j+2)) \
                                and (self.get(i+1,j+1) == self.get(i+2,j+2)):
                                winning_moves.append([i,j, self.get(i+1,j+1)])
                        except:
                            print("No spot here")
                    if (i==0 and j==2):
                        try:
                            if (not self.is_available(i+1,j-1)) and (not self.is_available(i+2,j-2)) \
                                and (self.get(i+1,j-1) == self.get(i+2,j-2)):
                                winning_moves.append([i,j, self.get(i+1,j-1)])
                        except:
                            print("No spot here")
                    #%% Checking diagonals from the right top and bottom
                    if (i==2 and j==0):
                        try:
                            if (not self.is_available(i-1,j+1)) and (not self.is_available(i-2,j+2)) \
                                and (self.get(i-1,j+1) == self.get(i-2,j+2)):
                                winning_moves.append([i,j, self.get(i-1,j+1)])
                        except:
                            print("No spot here")
                    if (i==2 and j==2):
                        try:
                            if (not self.is_available(i-1,j-1)) and (not self.is_available(i-2,j-2)) \
                                and (self.get(i-1,j-1) == self.get(i-2,j-2)):
                                winning_moves.append([i,j,self.get(i-1,j-1)])
                        except:
                            print("No spot here")
        return winning_moves
#%% gives list of all available spots on board                       
    # returns a list of all (x,y) coordinates that are still available on the board
    def print_available(self):
        available = []
        for i in range(self.__n):
            for x in range(self.__m):
                if self.is_available(i, x):
                    available.append([i,x])
        return available
player_board = Board(3,3,["x","o"],"|")
#%% Designing the player class
mark_x = False
mark_o = False
winner = False
class Player():

    def __init__(self, name, mark= random.randint(0, 1), won = False):
        global mark_x
        global mark_o
        self.name = name
        if (mark == 0 and mark_x == False):
            mark = "x"
            mark_x = True
        elif(mark == 1 and mark_o == False):
            mark = "o"
            mark_o = True
        if (mark == 0 and mark_x == True):
            mark = "o"
            mark_o = True
        if (mark == 1 and mark_o == True):
            mark = "x"
            mark_x = True
        self.mark = mark
        self.won = won
    # prints out the name of the player and whether they are X or O
    def __str__(self):
        s = "Hi my name is " + self.name + " and my mark is " + str(self.mark)
        return s
    # lets the player make a move on a board
    def move(self):
        # makes the player put their mark on a random part of the board
        move = False
        move_x = random.randint(0,2)
        move_y = random.randint(0,2)
        # checks if the move is available or not and moves to it if so
        # if it's not then it'll run again until it finds one that is
        while move == False:
            if (player_board.is_onboard(move_x,move_y)):
                if (player_board.is_available(move_x, move_y)):
                    player_board.set(move_x,move_y,self.mark)
                    move = True
                else:
                    self.move()
                
        # if there is a winning move then have the player move there
    def win(self):
        global winner
        for i in range(len(player_board.winningmoves())):
            if (player_board.winningmoves()[i][2] == self.mark):
                x = player_board.winningmoves()[i][0]
                y = player_board.winningmoves()[i][1]
                player_board.set(x,y,self.mark)
                winner = True
            if (winner == True):
                print("Congrats", self.name, "you win!")
#%% let two players play a game
player_1 = Player("Justin")
player_1_Move = True
player_2 = Player("Maddie")
player_2_Move = False
while (winner == False and not player_board.print_available() == []):
    if player_board.print_available() == []:
        print("The game is done!, no one wins!")
        break
    else:
        if (player_1_Move == True):
            player_1.win()
            if winner == False:
                player_1.move()
                player_1_Move = False
                player_2_Move = True
        if (player_2_Move == True):
            player_2.win()
            if winner == False:
                player_2.move()
                player_2_Move = False
                player_1_Move = True