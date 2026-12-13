# server.py
import socket

HOST = '127.0.0.1'
PORT = 8765

board = [' '] * 9
current_turn = 'X'
players = {}  # 'X': conn, 'O': conn

def check_win():
    wins = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] != ' ':
            return board[a]
    if ' ' not in board:
        return 'Draw'
    return None

def format_board():
    return (f" {board[0]} │ {board[1]} │ {board[2]} \n"
            f"───┼───┼───\n"
            f" {board[3]} │ {board[4]} │ {board[5]} \n"
            f"───┼───┼───\n"
            f" {board[6]} │ {board[7]} │ {board[8]} ")

def broadcast(msg):
    for conn in players.values():
        try:
            conn.sendall(msg.encode('utf-8'))
        except:
            pass

def main():
    global current_turn
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(2)
    
    print(f"🎮 Сервер запущен на {HOST}:{PORT}")
    print("⏳ Ожидание подключения 2 игроков...")

    players['X'] = server.accept()[0]
    print("✅ Игрок X подключился. Ожидание игрока O...")
    players['X'].sendall("Вы подключились! Ожидание второго игрока...\n".encode('utf-8'))
    
    players['O'] = server.accept()[0]
    print("✅ Игрок O подключился. Игра началась!")
    players['O'].sendall("Вы подключились! Игра началась.\n".encode('utf-8'))

    while True:
        winner = check_win()
        if winner:
            if winner == 'Draw':
                broadcast(f"\n{format_board()}\n🤝 Ничья!\n")
            else:
                broadcast(f"\n{format_board()}\n🏆 Игрок {winner} победил!\n")
            break
        
        broadcast(f"\n{format_board()}\n👉 Ход игрока {current_turn}. Введите число от 1 до 9:\n")
        
        conn = players[current_turn]
        try:
            data = conn.recv(1024).decode('utf-8').strip()
            move = int(data) - 1
            if 0 <= move <= 8 and board[move] == ' ':
                board[move] = current_turn
                current_turn = 'O' if current_turn == 'X' else 'X'
            else:
                conn.sendall("⚠️ Неверный ход! Попробуйте снова (число 1-9).\n".encode('utf-8'))
        except Exception:
            broadcast(f"\n⚠️ Игрок {current_turn} отключился. Игра окончена.\n")
            break

    for conn in players.values():
        conn.close()
    print("🏁 Игра завершена. Сервер остановлен.")

if __name__ == "__main__":
    main()