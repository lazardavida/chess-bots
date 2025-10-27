import random

class FullRandom:
    def __init__(self):
        self.description = "Makes random, valid moves"
        self.name = "Rando"
    def bot_info(self):
        return { "description": self.description, "name": self.name }
        
    def make_move(self, board):
        legal_moves = list(board.legal_moves)
        return random.choice(legal_moves)