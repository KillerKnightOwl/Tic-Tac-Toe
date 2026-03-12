	def get_scores(self, terminal):
		if self.winner == "HUMAN":
			x_wins = x_wins + 1
		elif self.winner == "AI":
			o_wins = o_wins + 1
		else:
			draws = 0 

