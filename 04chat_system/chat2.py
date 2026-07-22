import socket
import threading

nickname = input("Введите ваш никнейм: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 55555))

def receive():
    """Постоянное ожидание сообщений от сервера"""
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == 'NICK':
                client.send(nickname.encode('utf-8'))
            else:
                print(message)
        except:
            print(" Произошла ошибка подключения!")
            client.close()
            break

def write():
    """Отправка сообщений на сервер"""
    while True:
        message = f'{nickname}: {input("")}'
        client.send(message.encode('utf-8'))

# Запуск потоков, чтобы одновременно и отправлять, и принимать сообщения
receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()
