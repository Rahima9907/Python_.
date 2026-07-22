import socket
import threading

# Настройки сети (localhost означает запуск на вашем же компьютере)
HOST = '127.0.0.1'
PORT = 55555

# Запуск сервера
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
nicknames = []

def broadcast(message):
    """Рассылка сообщения всем участникам чата"""
    for client in clients:
        client.send(message)

def handle_client(client):
    """Обработка сообщений от конкретного клиента"""
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            # Если клиент отключился, удаляем его
            index = clients.index(client)
            clients.remove(client)
            client.close()
            nickname = nicknames[index]
            broadcast(f' {nickname} покинул чат.'.encode('utf-8'))
            nicknames.remove(nickname)
            break

def receive():
    """Ожидание новых подключений"""
    print(" Сервер запущен и ждет пользователей...")
    while True:
        client, address = server.accept()
        print(f" Подключился новый пользователь: {str(address)}")

        client.send('NICK'.encode('utf-8'))
        nickname = client.recv(1024).decode('utf-8')
        nicknames.append(nickname)
        clients.append(client)

        print(f" Имя пользователя: {nickname}")
        broadcast(f" {nickname} присоединился к чату!".encode('utf-8'))
        client.send(' Вы успешно подключились к чату!\n'.encode('utf-8'))

        # Запускаем отдельный поток для каждого клиента, чтобы они не мешали друг другу
        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

receive()
