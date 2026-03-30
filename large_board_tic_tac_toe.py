from cmath import rect
from turtle import width

import pygame
import numpy as np
from GameStatus_5120 import GameStatus
from multiAgents import minimax, negamax
import sys, random

mode = "player_vs_ai" # default mode for playing the game (player vs AI)

class RandomBoardTicTacToe:
    def __init__(self, size = (615, 780)):

        self.size = self.width, self.height = size
        # Define some colors
        self.BLACK = (0, 0, 0)
        self.WHITE = (255, 255, 255)
        self.GREEN = (0, 255, 0)
        self.RED = (255, 0, 0)

        # Symbol selection
        self.player_symbol = "X" # default symbol for human player

        # Grid Size
        self.GRID_SIZE = 4
        self. OFFSET = 5

        self.CIRCLE_COLOR = (140, 146, 172)
        self.CROSS_COLOR = (140, 146, 172)

        # This sets the WIDTH and HEIGHT of each grid location
        self.WIDTH = (self.size[0] - 35)/self.GRID_SIZE - self.OFFSET
        self.HEIGHT = (self.size[1] - 200)/self.GRID_SIZE - self.OFFSET

        # This sets the margin between each cell
        self.MARGIN = 5

        # Initialize pygame
        self.game_started = False
        self.game_over = False
        pygame.init()
        self.game_reset()


    def draw_game(self):
        # Create a 2 dimensional array using the column and row variables
        pygame.init()
        self.screen = pygame.display.set_mode(self.size)

        font = pygame.font.SysFont(None, 30)

        #Title
        pygame.display.set_caption("Tic-Tac-Toe Large Board")

        #Background
        self.screen.fill(self.WHITE)

        #Symbol Selection
        text = font.render("Select human player symbol", True, self.BLACK)
        self.screen.blit(text, (20, 10))

        pygame.draw.circle(self.screen, self.BLACK, (40, 50), 8, 1)
        text = font.render("Nought (O)", True, self.BLACK)
        self.screen.blit(text, (60, 42))

        pygame.draw.circle(self.screen, self.BLACK, (40, 80), 8, 1)
        text = font.render("Cross (X)", True, self.BLACK)
        self.screen.blit(text, (60, 72))

        if self.player_symbol == "O":
            pygame.draw.circle(self.screen, (0,120,255), (40, 50), 5)
        if self.player_symbol == "X":
            pygame.draw.circle(self.screen, (0,120,255), (40, 80), 5)

        # Board size selection
        text = font.render("Board size:", True, self.BLACK)
        self.screen.blit(text, (300, 55))

        pygame.draw.rect(self.screen, self.GREEN, [420, 50,60,30], border_radius=5)
        text = font.render ("3x3", True, self.BLACK)
        self.screen.blit(text,(432, 56))

        pygame.draw.rect(self.screen, self.GREEN, [500, 50,60,30], border_radius=5)
        text = font.render ("4x4", True, self.BLACK)
        self.screen.blit(text,(512, 56))

        # Start game button
        pygame.draw.rect(self.screen, (80,120,200), [380, 140, 145, 35], border_radius=10)
        text = font.render("Start game", True, self.WHITE)
        self.screen.blit(text, (400, 148))

        # Draw the grid
        self.grid = [
            [0, 1, 2],
            [3, 4, 5],
            [6, 7, 8]
        ]

        border_width = self.GRID_SIZE * (self.WIDTH + self.MARGIN) + self.MARGIN
        border_height = self.GRID_SIZE * (self.HEIGHT + self.MARGIN) + self.MARGIN

        pygame.draw.rect(self.screen, self.BLACK, [13.75, 180, border_width, border_height])

        for row in range(self.GRID_SIZE):
            for column in range(self.GRID_SIZE):
                color = self.WHITE
                pygame.draw.rect(self.screen, color, [(self.MARGIN + self.WIDTH) * column + self.MARGIN + 13.75,    # the margins 13.75 and 180 are to account for the margins set in init
                                                        (self.MARGIN + self.HEIGHT) * row + self.MARGIN + 180,
                                                        self.WIDTH, self.HEIGHT])
            
        pygame.display.update()

    def change_turn(self):

        if(self.game_state.turn_O):     #if it's O's turn, change to X's turn and update the caption to reflect this
            pygame.display.set_caption("Tic Tac Toe - O's turn")
        else:
            pygame.display.set_caption("Tic Tac Toe - X's turn")


    def draw_circle(self, x, y):
        pygame.draw.circle(self.screen, self.CIRCLE_COLOR,
                           (
                               int(x * (self.WIDTH + self.MARGIN) + self.MARGIN + self.WIDTH // 2) + 13.75,     
                               int(y * (self.HEIGHT + self.MARGIN) + self.MARGIN + self.HEIGHT // 2) + 180
                           ),
        int (self.WIDTH // 2 - 10), 3
        )        

    def draw_cross(self, x, y):
        # we have to create the cross with 2 lines since pygame doesn't actually have a cross function
        x1 = int(x * (self.WIDTH + self.MARGIN) + self.MARGIN + 13.75)
        y1 = int(y * (self.HEIGHT + self.MARGIN) + self.MARGIN + 180)
        
        pygame.draw.line(self.screen, self.CROSS_COLOR, (x1, y1), (x1 + self.WIDTH, y1 + self.HEIGHT), 3)
        pygame.draw.line(self.screen, self.CROSS_COLOR, (x1 + self.WIDTH, y1), (x1, y1 + self.HEIGHT), 3)

    def is_game_over(self):
        return self.game_state.is_terminal() # Check if the game is over 


    def move(self, move):
        self.game_state = self.game_state.get_new_state(move) # Update the game state with the new move made by the player and switch turns.


    def play_ai(self):
        self.change_turn() # Change the turn to the AI player before calling minimax to get the best move for the AI player. 
        pygame.display.update()
        terminal = self.game_state.is_terminal()

        if not terminal:    # If the game is not over, call minimax to get the best move for the AI player and make that move on the board.
            result = minimax(self.game_state, 5, False)

            if result is not None and result[1] is not None:    # Check if the result from minimax is not None and has a valid move before making the move on the board.
                score, move = result 
                self.move(move)
                if self.player_symbol == "X":               # If the human player is X, AI will draw an O, and vice versa.
                    self.draw_circle(move[1], move[0])
                else:
                    self.draw_cross(move[1], move[0])
                pygame.display.update()

            terminal = self.game_state.is_terminal()    # After the AI player makes its move, check if the game is over and get the scores to determine the winner of the game.
            scores = self.game_state.get_scores(terminal)   #
            print("Score:" + str(scores))

        if terminal: # If the game is over, set the game_over flag to True and display the winner of the game based on the scores.

            if self.is_game_over():
                self.game_over = True
                terminal = self.game_state.is_terminal()
                scores = self.game_state.get_scores(terminal)
                font = pygame.font.SysFont(None, 60)

            if scores >= 100:
                print ("Human Player wins")
            elif scores <= -100 :
                print ("AI wins")
            else :
                print ("Draw")


    def game_reset(self):
        self.draw_game()
        #resets the board to value 0 for all cels and creates a new game state with newly initialized board state
        self.board_state = np.zeros((self.GRID_SIZE, self.GRID_SIZE))   
        self.game_state = GameStatus(self.board_state, False)
        reset = 'yes'
        if reset == 'yes':
            self.grid = [
                [0, 0, 0],
                [0, 0, 0],
                [0, 0, 0]
            ]
            self.draw_game() 

        pygame.display.update()

    def play_game(self, mode = "player_vs_ai"):
        done = False

        clock = pygame.time.Clock()

        while not done:
            for event in pygame.event.get():  # User did something

                if event.type == pygame.QUIT:  # If user clicked close
                    done = True
                
                if event.type == pygame.MOUSEBUTTONUP:  # If the user clicks the mouse, get the position of the mouse and check if it is within the bounds of any of the buttons or the grid to make a move or select an option.
                    pos = pygame.mouse.get_pos()   
                    
                    # Symbol buttons
                    if 32 <= pos[0] <= 48 and 42 <= pos[1] <= 58 and not self.game_started:     # Switches player symbol to whichever radio button was clicked
                        self.player_symbol = "O"
                        self.draw_game()                                                        # Draw game to reset board state and update the symbol selection on the GUI
                    elif 32 <= pos[0] <= 48 and 72 <= pos[1] <= 88 and not self.game_started:
                        self.player_symbol = "X"
                        self.draw_game()

                    # Start/reset game button
                    if 380 <= pos[0] <= 525 and 140 <= pos[1] <= 175:
                        if self.game_over:      #if game over, reset board and start new game
                            self.game_started = False
                            self.board_state = np.zeros((self.GRID_SIZE, self.GRID_SIZE))
                            self.game_state = GameStatus(self.board_state, False)
                            self.game_over = False
                            self.draw_game()
                        else:                   #if game is not over, switch Start button to "In Progress" and start game
                            self.game_started = True
                            self.draw_game()
                            font = pygame.font.SysFont(None, 30)
                            pygame.draw.rect(self.screen, (200,220,245), [380, 140, 145, 35], border_radius=10)
                            text = font.render("In progress", True, self.WHITE)
                            self.screen.blit(text, (400, 148))
                        continue

                    #3x3
                    if 420 <= pos[0] <= 480 and 55 <= pos[1] <= 85:
                        self.GRID_SIZE = 3
                        self.WIDTH  = (self.size[0] - 35) / self.GRID_SIZE - self.OFFSET
                        self.HEIGHT = (self.size[1] - 200) / self.GRID_SIZE - self.OFFSET
                        self.board_state = np.zeros((self.GRID_SIZE, self.GRID_SIZE))
                        self.game_state = GameStatus(self.board_state, False)    # Get the position
                        self.game_over = False      # Implemented to prevent a bug where a new game would immediately start upon switching board sizes.
                        self.game_started = False
                        self.draw_game()
                    #4x4
                    elif 500 <= pos[0] <= 560 and 55 <= pos[1] <= 85:
                        self.GRID_SIZE = 4
                        self.WIDTH = (self.size[0] - 35)/self.GRID_SIZE - self.OFFSET
                        self.HEIGHT = (self.size[1] - 200)/self.GRID_SIZE - self.OFFSET
                        self.board_state = np.zeros((self.GRID_SIZE, self.GRID_SIZE))
                        self.game_state = GameStatus(self.board_state, False)    # Get the position
                        self.game_over = False      # Implemented to prevent a bug where a new game would immediately start upon switching board sizes.
                        self.game_started = False
                        self.draw_game()


                    elif self.game_started and not self.game_over:
                        column = int((pos[0] - 13.75 - self.MARGIN) // (self.WIDTH + self.MARGIN))  # Change the x/y screen coordinates to grid coordinates. Converted to int for self.grid indexing. Accounts for margins set in draw_game function and MARGIN from init.
                        row = int((pos[1] - 180 - self.MARGIN) // (self.HEIGHT + self.MARGIN))

                        if 0 <= row < self.GRID_SIZE and 0 <= column < self.GRID_SIZE and self.game_state.board_state[row][column] == 0:    # 0 <= row and 0 <= column fixes a bug that caused shapes to be drawn outside the board.
                            self.move((row, column))
                            if self.player_symbol == "X":       # If the human player is X, draw an X, and if the human player is O, draw an O.
                                self.draw_cross(column, row)
                            else:
                                self.draw_circle(column, row)
                            pygame.display.update()

                            # this game over is for 3x3
                            if self.is_game_over():
                                self.game_over = True
                                self.game_started = False
                                scores = self.game_state.get_scores(True)
                                
                                # Display the winner of the game based on the scores and show a "Play again" button to reset the game.
                                font = pygame.font.SysFont(None, 30)
                                pygame.draw.rect(self.screen, (80,120,200), [380, 140, 145, 35], border_radius=10)      
                                text = font.render("Play again", True, self.WHITE)
                                self.screen.blit(text, (400, 148))
                                
                                if scores >= 100:
                                    message = "Human Wins"
                                    color = self.GREEN
                                elif scores <= -100:
                                    message = "AI wins"
                                    color = self.RED
                                else:
                                    message = "Draw"
                                    color = self.RED

                                font = pygame.font.SysFont(None, 60)
                                text = font.render(message, True, color)
                                self.screen.blit(text, (self.size[0] // 2 -text.get_width() //2, self.size[1] // 2 - text.get_height() // 2))
                                pygame.display.update()

                            #this game over is for 4x4
                            else:
                                self.play_ai()
                                if self.is_game_over():
                                    self.game_over = True
                                    self.game_started = False
                                    scores = self.game_state.get_scores(True)

                                    if scores >= 100:
                                        message = "Human Wins"
                                        color = self.GREEN
                                    elif scores <= -100:
                                        message = "AI wins"
                                        color = self.RED
                                    else: 
                                        message = "Draw"
                                        color = self.RED
                                        
                                    font = pygame.font.SysFont(None, 60)
                                    text = font.render(message, True, color)
                                    self.screen.blit(text, (self.size[0] // 2 -text.get_width() //2, self.size[1] // 2 - text.get_height() // 2))
                                    pygame.display.update()

            # Update the screen with what was drawn.
            pygame.display.update()

        pygame.quit()
        sys.exit()

tictactoegame = RandomBoardTicTacToe()
tictactoegame.play_game(mode)       # Open application window and start game loop
