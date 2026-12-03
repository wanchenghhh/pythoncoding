"""
 客户端程序
"""
import socket

"""
 1: 创建客户端套接字对象
 2: 客户端连接服务器 connect(服务端ip,端口号)
 3: 发生消息给服务器
 4: 接收服务器信息
 5: 关闭客户端
"""
# 1:创建客户端套接字对象
client_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
# 2: 客户端连接服务器 # connect(服务端ip, 端口号)
client_socket.connect(('127.0.0.1',8848))
while True:
    # 3: 发生消息给服务器
    data = input('请输入您要发给服务端的消息:')
    client_socket.send(data.encode("utf8"))
    # 4: 接收服务器信息
    server_message_byte = client_socket.recv(1024)
    if len(server_message_byte) == 0 or server_message_byte is None:
        print('服务端终止了对话...')
        break
    server_message = server_message_byte.decode("utf8")
    print(f'服务器回复的消息:{server_message}')
# 5: 关闭客户端
client_socket.close()