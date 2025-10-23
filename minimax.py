#  here we define the minimax recursive algorithm. it returns the move with the minimum maximum and how much it is
#  the algorithm is a recursive function that has access to a copy of the board, to a function that can determine if
#  someone has won in the inputted board, a function that from the inputted board outputs an array of all the legal
#  moves that a certain player can do and a function that from a move that a player can do and a board outputs the board
#  corresponding to that move.

from random import choice as rand_element
from statistics_1 import get_good_spots, see_if_case_has_occured, save_case

total_cases_searched = 0
total_cases_needed = (pow(7, 7 + 1) - 1) / 6


def minimax(board, iterations, player_id, plays, func_who_wins, func_get_possible_moves, func_get_next_board, mother=True):
    global total_cases_searched, total_cases_needed
    if mother:
        total_cases_searched = 0
        initial_moves_result = see_if_case_has_occured(plays)
        if initial_moves_result != -1:
            return [initial_moves_result]

    moves = func_get_possible_moves(board, player_id)
    len_moves = len(moves)
    range_len_moves = range(len_moves)

    possible_boards = [None] * len_moves
    for i in range_len_moves:
        possible_boards[i] = func_get_next_board(board.copy(), player_id, moves[i])
        if func_who_wins(possible_boards[i]) == player_id:  # quickly checking if you can win in this move
            return [i, player_id, 0]

    if iterations > 0:
        if mother:
            more_valuable = divert_resources(board.copy(), player_id)
        else:
            more_valuable = [1, 2, 3, 4, 5]

        results = [minimax(possible_boards[i].copy(), iterations - (1 if moves[i] in more_valuable else 1.25),
                           3 - player_id, plays, func_who_wins, func_get_possible_moves,
                           func_get_next_board, mother=False) for i in range_len_moves]
        scores = [0 if result[1] == 0 else 1 if result[1] == player_id else -1 for result in results]
        lethalized_spots_per_move = [result[2] for result in results]

        lethalized_spots = scores.count(-1)
        total_cases_searched += len_moves

        print(str(int(100 * total_cases_searched / total_cases_needed)) + '%')

        max_score = max(scores)

        if mother:
            print('max_score: ' + str(max_score))

            if max_score == -1:
                results = [minimax(possible_boards[i].copy(), 0,
                                   3 - player_id, plays, func_who_wins, func_get_possible_moves,
                                   func_get_next_board, mother=False) for i in range_len_moves]
                scores = [0 if result[1] == 0 else 1 if result[1] == player_id else -1 for result in results]
                max_score = max(scores)
                max_score_index = [index for index, element in enumerate(scores) if (element == max_score)]
                return [moves[rand_element(max_score_index)], 0, 0]

            max_score_index = [index for index, element in enumerate(scores) if (element == max_score)]

            if len(max_score_index) > 1:  # trying to avoid enemy create lethal spots
                move_score = [lethalized_spots_per_move[i] for i in max_score_index]
                min_move_score = min(move_score)
                min_lethalized_spots_index = [i for i in range(len(max_score_index)) if (move_score[i] == min_move_score)]

                if len(min_lethalized_spots_index) > 1:  # trying to create future lines
                    better_moves = [moves[max_score_index[i]] for i in min_lethalized_spots_index]
                    return [save_case(plays, get_good_spots(board, player_id, better_moves)),
                            0 if max_score == 0 else player_id if max_score == 1 else 3 - player_id, lethalized_spots]

                return [save_case(plays, moves[max_score_index[rand_element(min_lethalized_spots_index)]]),
                        0 if max_score == 0 else player_id if max_score == 1 else 3 - player_id, lethalized_spots]

            return [save_case(plays, moves[max_score_index[0]]),
                    0 if max_score == 0 else player_id if max_score == 1 else 3 - player_id, lethalized_spots]

        return [None, 0 if max_score == 0 else player_id if max_score == 1 else 3 - player_id, lethalized_spots]

    return [rand_element(moves), 0, 0]


def who_wins(board):
    for i in range(7):  # vertical check
        for j in range(3):
            if board[i * 6 + j] != 0:
                if board[i * 6 + j] == board[i * 6 + j + 1] == board[i * 6 + j + 2] == board[i * 6 + j + 3]:
                    return board[i * 6 + j]

    for i in range(4):  # horizontal check
        for j in range(6):
            if board[i * 6 + j] != 0:
                if board[i * 6 + j] == board[i * 6 + j + 6] == board[i * 6 + j + 12] == board[i * 6 + j + 18]:
                    return board[i * 6 + j]

    for i in range(4):  # diagonal check 1
        for j in range(3):
            if board[i * 6 + j] != 0:
                if board[i * 6 + j] == board[i * 6 + j + 7] == board[i * 6 + j + 14] == board[i * 6 + j + 21]:
                    return board[i * 6 + j]

    for i in range(4):  # diagonal check 2
        for j in range(3, 6):
            if board[i * 6 + j] != 0:
                if board[i * 6 + j] == board[i * 6 + j + 5] == board[i * 6 + j + 10] == board[i * 6 + j + 15]:
                    return board[i * 6 + j]

    return 0


def get_possible_moves(board, player_id):  # this function return the moves that player PLAYER_ID can do.
    moves = []
    for i in range(7):
        if board[i * 6] == 0:
            moves.append(i)
    return moves


def get_next_board(board, player_id, move):  # this function does MOVE as PLAYER_ID in BOARD and returns a new board.
    for i in range(move * 6 + 5, move * 6 - 1, -1):
        if board[i] == 0:
            board[i] = player_id
            return board
    return board


def divert_resources(board, player_id):
    enemy_id = 3 - player_id
    columns_with_enemy = [column for column in range(7) if (enemy_id in board[column * 6: column * 6 + 6])]
    columns_offset_m1 = [(column - 1) for column in columns_with_enemy if (column - 1 >= 0)]
    columns_offset_p1 = [(column + 1) for column in columns_with_enemy if (column + 1 < 7)]
    result = list(set(columns_offset_m1 + columns_with_enemy + columns_offset_p1))
    result.sort()
    return result
