import json
from random import choice as rand_element

def get_board_value():
    board = [0] * 42
    total_lines = 0

    for x in range(4):  # horizontal
        for y in range(6):
            total_lines += 1
            for k in range(4):
                board[(x + k) * 6 + y] += 1

    for x in range(7):  # vertical
        for y in range(3):
            total_lines += 1
            for k in range(4):
                board[x * 6 + y + k] += 1

    for x in range(4):  # diagonal
        for y in range(3):
            total_lines += 2
            for k in range(4):
                board[x * 6 + y + 7 * k] += 1
                board[x * 6 - y + 5 * k + 5] += 1

    return [element / total_lines for element in board]


def get_good_spots(board, player_id, moves):
    enemy_id = 3 - player_id

    available_lines = [[]] * 4  # 0: horiz, 1: vert, 2: diag1, 3: diag2

    for x in range(4):  # horizontal
        for y in range(6):
            can_be_done = True
            for k in range(4):
                if board[(x + k) * 6 + y] == enemy_id:
                    can_be_done = False
                    break
            if can_be_done:
                for k in range(4):
                    available_lines[0].append((x + k) * 6 + y)

    for x in range(7):  # vertical
        for y in range(3):
            can_be_done = True
            for k in range(4):
                if board[x * 6 + y + k] == enemy_id:
                    can_be_done = False
                    break
            if can_be_done:
                for k in range(4):
                    available_lines[1].append(x * 6 + y + k)

    for x in range(4):  # diagonal
        for y in range(3):
            can_be_done1 = True
            can_be_done2 = True
            for k in range(4):
                if board[x * 6 + y + k * 7] == enemy_id:
                    can_be_done1 = False
                if board[x * 6 - y + k * 5 + 5] == enemy_id:
                    can_be_done2 = False
            for k in range(4):
                if can_be_done1:
                    available_lines[2].append(x * 6 + y + k * 7)
                if can_be_done2:
                    available_lines[3].append(x * 6 - y + k * 5 + 5)

    move_scores = [0] * len(moves)
    for move in moves:
        index = moves.index(move)
        for i in range(move * 6 + 5, move * 6 - 1, -1):
            if board[i] == 0:
                for k in range(4):
                    move_scores[index] += available_lines[k].count(i)

    best_move_score = max(move_scores)
    best_moves = [moves[i] for i in range(len(move_scores)) if (move_scores[i] == best_move_score)]

    return rand_element(best_moves)


def see_if_case_has_occured(plays):
    plays_short = ''
    plays_short_mirror = ''
    for element in plays:
        plays_short += str(element)
        plays_short_mirror += str(6 - element)


    with open('cases.json') as json_file:
        cases = json.load(json_file)
        json_file.close()

    if plays_short in cases:
        return cases[plays_short]

    if plays_short_mirror in cases:
        return 6 - cases[plays_short_mirror]

    return -1

def save_case(plays, move):
    with open('cases.json') as json_file:
        cases = json.load(json_file)
        json_file.close()

    short_plays = ''
    for element in plays:
        short_plays += str(element)

    cases[short_plays] = move

    with open('cases.json', 'w') as json_file:
        json.dump(cases, json_file, indent=4)
        json_file.close()

    return move