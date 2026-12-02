import sys

LINES = ((0,1,2), (3,4,5), (6,7,8), (0,3,6),
         (1,4,7), (2,5,8), (0,4,8), (2,4,6))

def outcome(board):
    for a, b, c in LINES:
        if board[a] != '.' and board[a] == board[b] == board[c]:
            return 10 if board[a] == 'X' else -10
    return 0 if '.' not in board else None

def display(board):
    for i in range(0, 9, 3):
        print(' '.join(board[i:i + 3]))


def search(board, player, stats, alpha=-float('inf'), beta=float('inf')):
    stats['nodes'] += 1
    terminal = outcome(board)
    if terminal is not None:
        return terminal, None
    best, move = (-float('inf') if player == 'X' else float('inf')), None
    for i in range(9):
        if board[i] != '.':
            continue
        board[i] = player
        score, _ = search(board, 'O' if player == 'X' else 'X',
                          stats, alpha, beta)
        board[i] = '.'
        if move is None or (score > best if player == 'X' else score < best):
            best, move = score, i
        if player == 'X':
            alpha = max(alpha, best)
        else:
            beta = min(beta, best)
        if beta <= alpha:
            stats['cutoffs'] += 1
            break
    return best, move

def play(interactive=False):
    board, player = ['.'] * 9, 'X'
    print('Human is X; computer is O.' if interactive else 'Optimal self-play')
    while outcome(board) is None:
        stats = {'nodes': 0, 'cutoffs': 0}
        score, move = search(board, player, stats)
        if interactive and player == 'X':
            print('Recommended row and column:', move // 3, move % 3)
            while True:
                try:
                    row, col = map(int, input('Enter row col (0-2): ').split())
                    if 0 <= row < 3 and 0 <= col < 3 and board[3*row+col] == '.':
                        move = 3*row + col
                        break
                except ValueError:
                    pass
                print('Invalid move. Try again.')
        board[move] = player
        print(f'{player} -> ({move // 3}, {move % 3}); score={score}; '
              f'nodes={stats["nodes"]}; cutoffs={stats["cutoffs"]}')
        display(board)
        player = 'O' if player == 'X' else 'X'
    result = outcome(board)
    print('Result:', 'Draw' if result == 0 else ('X wins' if result > 0 else 'O wins'))

if __name__ == '__main__':
    play(interactive='--play' in sys.argv)
