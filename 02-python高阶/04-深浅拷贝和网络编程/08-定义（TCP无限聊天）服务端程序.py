"""
 完成TCP服务端程序 无限聊天
"""
import socket
# 1 创建服务端对象
server_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
# 2 设置ip  端口号 元组形式
server_socket.bind(('',8848))
# 3 设置监听个数
server_socket.listen(128)
print('服务端已启动,等待客户端连接~~~')
# 服务可以处理多个客户端连接
while True: #循环---将来可以接收 多个客户端
    # 4 等待客户端连接   # 如果客户端没有连接 卡着
    client_socket,client_addr=server_socket.accept() # 返回值 是客户端对象以及客户端地址元组数据
    #             地址 里面存的是多个地址 一般获取第一个数据
    print(f'有客户端:{client_addr[0]}  来访问了~~~')
    while True:
        # 5:接受客户端数据
        client_messgae_byte = client_socket.recv(1024) # 用1KB空间接收
        if len(client_messgae_byte) == 0 or client_messgae_byte is None:
            print(f'客户端:{client_addr[0]}下线了')
            break
        # 解码字节数据
        client_message = client_messgae_byte.decode("utf8")
        print(f'客户端:{client_addr[0]}说:{client_message}')
        # 6:回复客户端
        data = input('请输入您给客户端的数据:')
        client_socket.send(data.encode("utf8"))
    # 7 关闭资源
    client_socket.close() # 服务器把客户端踢下线