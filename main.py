board = ['' for _ in range(9)]

def print_board():
    print()
    print(board[0] + '  | ' + board[1] + ' |  ' + board[2])
    print("--+---+--")
    print(board[3] + '  | ' + board[4] + ' |  ' + board[5])
    print("--+---+--")
    print(board[6] + '  | ' + board[7] + ' | ' + board[8])
    print()

def winning(player):
    winning_condition = [[0,1,2],[0,4,8],[0,3,6],[1,4,7],[2,5,8],[2,4,7],
                     [3,4,5],[6,7,8]]
    for conditions in winning_condition:
        if board[conditions[0]] == player \
            and board[conditions[1]] and board[conditions[2]] == player:
            return True
    return False

def draw():
     return '' not  in board

current_player = 'x'

while True:
    print_board()

    position = int(input(f'{current_player} enter a position from (1-9)')) - 1

    if board[position] == '':
        board[position] = current_player

    else:
        print('position taken, choose another position: ')

    if winning(current_player):
        print_board()
        print(f'player {current_player} has won!')
        break

    if draw():
        print_board()
        print('its a draw')
        break

    if current_player == 'x':
        current_player = 'o'
    else:
        current_player = 'x'
