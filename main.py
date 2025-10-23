# Connect 4, standard rules, maybe add an ai? Definitely will have a minimax bot.
import random
import tkinter as tk
from window import Window
from minimax import *

bot_active = True
delay = 0

board = [0] * 42  # yellows are 1s, reds are 2s, empty space is 0.
# the board is an array of 42 spaces, in which each group of 6 consecutive numbers is a column, the first number is the
# top leftest space.
turn = random.randint(1, 2)  # 1 is player, 2 is bot unless specified.

plays = []


def draw():
    global board, turn, bot_active, delay, plays
    main_window.cnv.delete("all")
    # don't write code over this

    # drawing board
    for i in range(7):
        for j in range(6):
            fill = '#' + ('fff' if board[i * 6 + j] == 0 else ('f00' if board[i * 6 + j] == 1 else 'ff0'))
            main_window.cnv.create_oval(i * 130 + 7, j * 130 + 7, (i + 1) * 130 - 7, (j + 1) * 130 - 7, fill=fill,
                                        outline='#00008b', width='14', activefill=f'#f{"7" if turn == 1 else "f"}7')

    if turn == 2 and bot_active and delay == 0:
        move = minimax(board=board, iterations=7, player_id=turn, plays=plays, func_who_wins=who_wins,
                       func_get_possible_moves=get_possible_moves, func_get_next_board=get_next_board)[0]
        plays.append(move)
        board = get_next_board(board=board.copy(), player_id=turn,
                               move=move)
        print('move: ' + str(move))
        turn = 3 - turn
        delay = 100
        if who_wins(board) != 0:
            print(who_wins(board))
            board = [0] * 42
            turn = random.randint(0, 2)
            plays = []
            delay = 3000


    delay = max(delay - 1, 0)

    # don't write code after this
    main_window.root.after(1, draw)


def key_pressed(event):
    key = event.keysym


def mouse_pressed(event):
    global board, turn, bot_active, delay, plays
    if turn == 1 or not bot_active:
        if pow(event.x % 130 - 65, 2) + pow(event.y % 130 - 65,
                                            2) <= 4225:  # 4225 is 65^2, 65*2 is 130 (the radius of the
            # circles), so this detects if the mouse was in a circle when it was pressed.
            columns = event.x // 130  # the column to which the player wants to add a piece.
            if columns in get_possible_moves(board=board, player_id=turn):
                board = get_next_board(board=board.copy(), player_id=turn, move=columns)
                turn = 3 - turn
                delay = 100
                plays.append(columns)


if __name__ == '__main__':
    main_window = Window(title='Connect 4', w=910, h=780, bg='#00f')
    main_window.root.bind("<KeyPress>", key_pressed)
    main_window.root.bind("<Button-1>", mouse_pressed)
    draw()
    tk.mainloop()
