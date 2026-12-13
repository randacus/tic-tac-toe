# client.py
import socket

HOST = '127.0.0.1'
PORT = 8765

def main():
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((HOST, PORT))
        print("✅ Подключено к серверу!")
        
        while True:
            data = client.recv(4096).decode('utf-8')
            if not data:
                print("\n⚠️ Соединение разорвано сервером.")
                break
            
            print(data, end='')
            
            # Если сервер ждет ввода хода от этого клиента
            if "Введите число от 1 до 9:" in data:
                move = input("👉 Ваш ход: ").strip()
                client.sendall((move + '\n').encode('utf-8'))
            # Если игра закончилась
            elif "победил" in data or "Ничья" in data or "отключился" in data:
                print("\n🏁 Игра завершена. Нажмите Enter для выхода.")
                input()
                break
                
    except ConnectionRefusedError:
        print("❌ Не удалось подключиться. Убедитесь, что server.py запущен.")
    except KeyboardInterrupt:
        print("\n⚠️ Соединение разорвано пользователем.")
    except Exception as e:
        print(f"\n❌ Ошибка: {e}")
    finally:
        try:
            client.close()
        except:
            pass

if __name__ == "__main__":
    main()