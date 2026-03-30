from shutil import move

from GameStatus_5120 import GameStatus


def minimax(game_state: GameStatus, depth: int, maximizingPlayer: bool, alpha=float('-inf'), beta=float('inf')): 
	terminal = game_state.is_terminal() 
	if (depth==0) or (terminal): #if we are at a leaf node or terminal node, return the score of the current game state
		newScores = game_state.get_scores(terminal)
		return newScores, None
	best_move = None
	moves = game_state.get_moves()
	
	if not moves: #if there are no moves left, return the score of the current game state
		return game_state.get_scores(terminal), None   
	
	if maximizingPlayer: 
		value = float('-inf')	# Start with the lowest possible value so any real score will be larger

		for move in moves:		    # Loop through every possible move from the current board state
			new_state = game_state.get_new_state(move)	# Get the new board state after making the move
			new_score, _ = minimax(new_state, depth-1, False, alpha, beta) # Recursively call minimax on the new board state with depth-1 and minimizing player

			if new_score > value: 		# If the score from the minimax call is greater than the current value, update the value and best move
				value = new_score
				best_move = move 
			alpha = max (alpha, value) # Update alpha with the maximum value
			if beta <= alpha:
				break
	else:
		value = float('inf')

		for move in moves:
			new_state = game_state.get_new_state(move)
			new_score, _ = minimax(new_state, depth-1, True, alpha, beta)

			if new_score < value: # If the score from the minimax call is less than the current value, update the value and best move
				value = new_score
				best_move = move

			beta = min(beta, value) # Update beta with the minimum value

			if beta <= alpha:
				break
			
	return value, best_move

	"""
    YOUR CODE HERE TO FIRST CHECK WHICH PLAYER HAS CALLED THIS FUNCTION (MAXIMIZING OR MINIMIZING PLAYER)
    YOU SHOULD THEN IMPLEMENT MINIMAX WITH ALPHA-BETA PRUNING AND RETURN THE FOLLOWING TWO ITEMS
    1. VALUE
    2. BEST_MOVE
    
    THE LINE TO RETURN THESE TWO IS COMMENTED BELOW WHICH YOU CAN USE
    """

	# return value, best_move

def negamax(game_status: GameStatus, depth: int, turn_multiplier: int, alpha=float('-inf'), beta=float('inf')):
	terminal = game_status.is_terminal()
	if (depth==0) or (terminal):
		scores = game_status.get_negamax_scores(terminal)
		return scores, None
	
	best_move = None
	moves= game_status.get_moves()

	value = float('-inf')

	for move in move:
		new_state = game_status.get_new_state(move)
		new_score, _ = -negamax(new_state, depth-1, -turn_multiplier, -beta, -alpha) # Negate the score returned by the recursive call to negamax and switch the sign of alpha and beta for the next level of recursion
		new_score = -new_score 							# Negate the score to get the correct value for the current player

		if new_score > value:
			value = new_score
			best_move = move 

		alpha = max(alpha, value) # Update alpha with the maximum value

		if alpha >= beta:
			break

	return value * turn_multiplier, best_move	


