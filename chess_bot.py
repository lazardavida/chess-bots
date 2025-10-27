import chess
import chess.pgn
import bots

if __name__ == "__main__":
    board = chess.Board()

    p1 = bots.BetterBot()
    p2 = bots.FullRandom()

    NUM_ROUNDS = 1
    GAMES_PER_ROUND = 1
    PGNS = []
    # Track results - P1, P2, D
    results = [0, 0, 0]
    all_moves = []

    for i in range(NUM_ROUNDS):
        for j in range(GAMES_PER_ROUND):
            # Every other game, players swap color
            if j % 2 == 0:
                white = p1
                black = p2
            else:
                white = p2
                black = p1
            # Reset the board
            board = chess.Board()
            # Prep the PGN
            game_pgn = chess.pgn.Game()
            game_pgn.headers["Event"] = "Chess bot battle"
            game_pgn.headers["Round"] = str(i+1)
            game_pgn.headers["Match"] = str(j+1)
            game_pgn.headers["White"] = white.bot_info()['name']
            game_pgn.headers["Black"] = black.bot_info()['name']
            node = None

            # Ask bots to make move as long as game isn't finished
            while not (board.is_checkmate() or board.is_stalemate() or board.is_insufficient_material() or board.can_claim_draw()):
                # board.turn is True if it's white's turn
                if board.turn:
                    move = white.make_move(board)
                    if node == None:
                        node = game_pgn.add_variation(move)
                    else: 
                        node = node.add_variation(move)
                else:
                    move = black.make_move(board)
                    node = node.add_variation(move)

                board.push(move)
                all_moves.append(p1.get_move_evals())
            # End of game -- track results
            game_pgn.headers["Result"] = board.result()
            if board.result() == "1-0":
                if white == p1: results[0] += 1
                else: results[1] += 1
            elif board.result() == "0-1":
                if white == p1: results[1] += 1
                else: results[0] += 1
            else: results[2] += 1
        PGNS.append(game_pgn)

    
    for i in range(len(all_moves)-1):
        print(f"MOVE {i}:  {sorted(all_moves[i], key=lambda x: x['eval'])}")
    print (PGNS[0])
        