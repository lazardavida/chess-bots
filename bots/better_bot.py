import random
import chess
import logging

class BetterBot:
    def __init__(self):
        self.description = "Basic chess bot with minimum intelligence"
        self.name = "Better Bot v1"
        self.board = None
        logging.basicConfig(level=logging.INFO)
        self.all_moves = []

    def bot_info(self):
        return { "description": self.description, "name": self.name }
    
    def get_move_evals(self):
        return self.all_moves
    
    def piece_value(self, piece=None, square=None):
        if piece == None:
            piece = self.board.piece_at(square)
        if piece == None: return 0.0
        if piece.piece_type == chess.PAWN: return 1.0
        if piece.piece_type == chess.KNIGHT: return 3.0
        if piece.piece_type == chess.BISHOP: return 3.5
        if piece.piece_type == chess.ROOK: return 5.0
        if piece.piece_type == chess.QUEEN: return 9.0
        return 0.0
    
    
    def eval_values(self, move_type):
        if move_type == "check":
            return 1.0
        if move_type == "attack":
            return 0.0
        if move_type == "defend": 
            return 2.0
        if move_type == "castle":
            return 10.0
        if move_type == "control_center":
            return 5.0
        return 0
    
    def evaluate_move(self, move):
        eval = 0.0
        ### Attacking
        # Check if we have an advantagous capture
        if self.board.is_capture(move):
            attack_value = self.piece_value(square=move.from_square)
            capture_value = self.piece_value(square=move.to_square)
            # The better the potential trade, the better the move
            eval += (capture_value - attack_value)
        else:
            # See if we can attack something instead
            attacking_squares = self.board.attacks(move.to_square)
            if len(attacking_squares) > 0:
                attack_value = self.piece_value(square=move.from_square)
                eval += self.eval_values("attack")
                self.board.push(move)
                for square in attacking_squares:
                    attacked_piece_value = self.piece_value(square=square)
                    eval += attacked_piece_value
                    if self.board.turn:
                        defend_color = chess.BLACK
                    else: defend_color = chess.WHITE
                    square_defenders = self.board.attackers(defend_color, move.to_square)
                    if len(square_defenders) > 0:
                        eval -= attack_value
                self.board.pop()
        # Checks count for something, right?
        if self.board.gives_check(move):
            eval += self.eval_values("check")

        ### Defending
            
        ### Opening phase
        # Opening phase defined as <= 20 total board moves
        if len(self.board.move_stack) <= 20:
            if self.board.is_castling(move): eval += self.eval_values("castle")

        ### Misc
        # We don't want to draw
        if self.check_for_draw(move):
            eval -= 100.0

        return eval
    
    def check_for_mate(self, move):
        self.board.push(move)
        if self.board.is_checkmate():
            self.board.pop()
            return True
        self.board.pop()
        return False

    def check_for_draw(self, move):
        self.board.push(move)
        if self.board.can_claim_draw():
            self.board.pop()
            return True
        self.board.pop()
        return False
        
    def make_move(self, board):
        self.board = board
        legal_moves = list(self.board.legal_moves)
        # Best moves is an array which will track all moves that have our highest evaluation
        self.all_moves = []
        best_moves = [{ "move": None, "eval": -100.0}]
        for move in legal_moves:
            # Always play M-1
            if self.check_for_mate(move): return move
            eval = self.evaluate_move(move)
            self.all_moves.append({ "move": move, "eval": eval})
            # Give us a way to just return a move to prioritize
            if eval >= 100:
                return move
            # If the best move has the same evaluation as our current best move, track it here
            if eval == best_moves[0]['eval']:
                best_moves.append({ "move": move, "eval": eval})
            # If the best move is better than any other best move, reset the array with the new best move
            if eval > best_moves[0]['eval']:
                best_moves = [{ "move": move, "eval": eval}]
        # Pick a random move from our list of best moves
        # This is to prevent the bot from always choosing first moves as returned by legal_moves[]
        # The bot actually does worse than random otherwise :)
        return random.choice(best_moves)['move']