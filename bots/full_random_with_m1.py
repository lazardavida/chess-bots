import random

class FullRandomWithMate1:
    def __init__(self):
        self.description = "Makes random, valid moves but always played M-1"
        self.name = "Rando w/ Mate"
    def bot_info(self):
        return { "description": self.description, "name": self.name }
        
    def make_move(self, board):
        legal_moves = list(board.legal_moves)

        for move in legal_moves:
            board.push(move)
            if board.is_checkmate():
                board.pop()
                return move
            board.pop()
        return random.choice(legal_moves)