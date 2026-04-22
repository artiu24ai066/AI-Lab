import math

board = [' ' for _ in range(9)]

def print_board():
    print()
    for i in range(0, 9, 3):
        print(board[i], '|', board[i+1], '|', board[i+2])
    print()

def check_winner(b):
    win_states = [(0,1,2),(3,4,5),(6,7,8),
                  (0,3,6),(1,4,7),(2,5,8),
                  (0,4,8),(2,4,6)]
    
    for a,b1,c in win_states:
        if b[a] == b[b1] == b[c] and b[a] != ' ':
            return b[a]
    return None

def is_moves_left():
    return ' ' in board

def minimax(is_max):
    winner = check_winner(board)

    if winner == 'O':
        return 10
    elif winner == 'X':
        return -10
    elif not is_moves_left():
        return 0

    if is_max:
        best = -math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                best = max(best, minimax(False))
                board[i] = ' '
        return best
    else:
        best = math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                best = min(best, minimax(True))
                board[i] = ' '
        return best

def best_move():
    best_val = -math.inf
    move = -1

    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            move_val = minimax(False)
            board[i] = ' '

            if move_val > best_val:
                move = i
                best_val = move_val

    return move

# Game Loop
while True:
    print_board()
    pos = int(input("Enter position (0-8): "))
    board[pos] = 'X'

    if check_winner(board) == 'X':
        print_board()
        print("You Win!")
        break

    if not is_moves_left():
        print("Draw!")
        break

    ai = best_move()
    board[ai] = 'O'

    if check_winner(board) == 'O':
        print_board()
        print("AI Wins!")
        break

    if not is_moves_left():
        print("Draw!")
        break
    