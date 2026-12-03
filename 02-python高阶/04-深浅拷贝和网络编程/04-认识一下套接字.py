"""
 网络编程都是用Scoket套接字完成
   socket可以实现不同主机间的通信！！
  学习如何创建
    1:导包  import socket
    2:创建对象
     socket(ip协议,传输方式)
"""
import socket
# 创建对象  socket.AF_INET  ipv4 ,socket.SOCK_STREAM tcp
s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
# 打印s
print(s) # <socket.socket fd=532, family=2, type=1, proto=0>