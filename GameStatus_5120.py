# -*- coding: utf-8 -*-


class GameStatus:


	def __init__(self, board_state, turn_O):

		self.board_state = board_state
		self.turn_O = turn_O
		self.oldScores = 0

		self.winner = ""


	def is_terminal(self):
		# done with this section 
		for rows in self.board_state:
			for cell in rows:
				if cell == 0:
					return False
		return True


			
		"""
        YOUR CODE HERE TO CHECK IF ANY CELL IS EMPTY WITH THE VALUE 0. IF THERE IS NO EMPTY
        THEN YOU SHOULD ALSO RETURN THE WINNER OF THE GAME BY CHECKING THE SCORES FOR EACH PLAYER 
        """
		

	def get_scores(self, terminal): 
		#Done
		#triplet is three in a row in this case a win
		rows = len(self.board_state)
		cols = len(self.board_state[0])
		scores = 0
		check_point = 3 if terminal else 2

		for row in self.board_state:
			if all (cell == -1 for cell in row ):
				scores += 1
			elif all (cell == 1 for cell in row):
				scores -= 1
		for col in range(len(self.board_state[0])):
			if all (self.board_state[row][col] == -1 for row in range(len(self.board_state))):
						scores += 1
			elif all (self.board_state[row][col] == 1 for row in range(len(self.board_state))):
						scores -= 1
		# code for diagonals
		if all (self.board_state [i][i] == -1 for i in range(rows)):
				scores += 1
		elif all (self.board_state [i][i] == 1 for i in range(rows)):
				scores -= 1

		if all (self.board_state [i][rows - 1 - i] == -1 for i in range(rows)):
				scores += 1
		elif all (self.board_state [i][rows - 1 - i] == 1 for i in range(rows)):
				scores -= 1




		"""
        YOUR CODE HERE TO CALCULATE THE SCORES. MAKE SURE YOU ADD THE SCORE FOR EACH PLAYER BY CHECKING 
        EACH TRIPLET IN THE BOARD IN EACH DIRECTION (HORIZONAL, VERTICAL, AND ANY DIAGONAL DIRECTION)
        
        YOU SHOULD THEN RETURN THE CALCULATED SCORE WHICH CAN BE POSITIVE (HUMAN PLAYER WINS),
        NEGATIVE (AI PLAYER WINS), OR 0 (DRAW)
        
        """        

		return scores
		
	    

	def get_negamax_scores(self, terminal):
		
		#Done with this section
		rows = len(self.board_state)
		cols = len(self.board_state[0])
		scores = 0
		check_point = 3 if terminal else 2
		
		#horizontal 
		for row in self.board_state:
			if all (cell == -1 for cell in row ):
				scores += 100
			elif all (cell == 1 for cell in row):
				scores -= 100

		#vertical
		for col in range(len(self.board_state[0])):
			if all (self.board_state[row][col] == -1 for row in range(len(self.board_state))):
						scores += 100
			elif all (self.board_state[row][col] == 1 for row in range(len(self.board_state))):
						scores -= 100

		#diagonals
		if all (self.board_state [i][i] == -1 for i in range(rows)):
				scores += 100
		elif all (self.board_state [i][i] == 1 for i in range(rows)):
				scores -= 100

		if all (self.board_state [i][rows - 1 - i] == -1 for i in range(rows)):
				scores += 100
		elif all (self.board_state [i][rows - 1 - i] == 1 for i in range(rows)):
				scores -= 100


		return scores	
		"""
        YOUR CODE HERE TO CALCULATE NEGAMAX SCORES. THIS FUNCTION SHOULD EXACTLY BE THE SAME OF GET_SCORES UNLESS
        YOU SET THE SCORE FOR NEGAMX TO A VALUE THAT IS NOT AN INCREMENT OF 1 (E.G., YOU CAN DO SCORES = SCORES + 100 
                                                                               FOR HUMAN PLAYER INSTEAD OF 
                                                                               SCORES = SCORES + 1)
        """

	def get_moves(self):
		#done
		moves = []

		for row in range(len(self.board_state)):
			for col in range(len(self.board_state[0])):
				if self.board_state[row][col] == 0:
					moves.append((row, col))
		"""
        YOUR CODE HERE TO ADD ALL THE NON EMPTY CELLS TO MOVES VARIABLES AND RETURN IT TO BE USE BY YOUR
        MINIMAX OR NEGAMAX FUNCTIONS
        """
		return moves


	def get_new_state(self, move):
		new_board_state = self.board_state.copy()
		x, y = move[0], move[1]
		new_board_state[x,y] = 1 if self.turn_O else -1
		return GameStatus(new_board_state, not self.turn_O)
		
