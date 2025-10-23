from minimax import *
import json

def case_generator():  # for played == 3
    cases = {}

    move1 = 3

    for move0 in range(7):
        for move2 in range(7):
            plays = str(move0) + str(move1) + str(move2)
            board = get_next_board([0] * 42, 1, move0)
            board = get_next_board(board.copy(), 2, move1)
            board = get_next_board(board.copy(), 1, move2)
            cases[plays] = minimax(board=board, iterations=7, player_id=2, plays=[move0, move1, move2],
                                   func_who_wins=who_wins, func_get_possible_moves=get_possible_moves,
                                   func_get_next_board=get_next_board)[0]

    with open('cases.json', 'w') as fp:
        json.dump(cases, fp, indent=4)
        fp.close()


case_generator()
