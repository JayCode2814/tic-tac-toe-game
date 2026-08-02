board = [str(i) for i in range(9)]

def print_board():
    print()
    print(board[0] + '  | ' + board[1] + ' |  ' + board[2])
    print("--+---+--")
    print(board[3] + '  | ' + board[4] + ' |  ' + board[5])
    print("--+---+--")
    print(board[6] + '  | ' + board[7] + ' |  ' + board[8])
    print()

def winning_conditions(player):
    winning_condition = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8)
                         ,(0,4,8),(2,4,6)]
    for condition in winning_condition:
        if board[condition[0]] == player and board[condition[1]] == player and board[condition[2]] == player:
            return True

    return False

def draw():
    for cell in board:
        if cell not in ['x','o']:
            return False
    return True

current_player = 'x'

while True:
    print_board()

    position = int(input(f'{current_player} enter a position from(0-8:) '))

    if board[position] not in ['x','o']:
        board[position] = current_player
    else:
        print('choose another position')

    if winning_conditions(current_player):
        print_board()
        print(f'{current_player}, you won')
        break

    if draw():
        print_board()
        print('It is a draw')
        break
    if current_player == 'x':
        current_player = 'o'
    else:
        current_player = 'x'
