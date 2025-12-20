"""
Python基础.041-字符编码 的 Docstring
字符编码是计算机科学中的一个重要概念，涉及将字符转换为计算机可处理的二进制数据的过程。
在Python中，理解字符编码对于处理文本数据、文件读写和网络通信等操作至关重要。
1. 字符编码的基本概念：
字符编码是一种将字符映射到特定二进制表示的方法。常见的字符编码包括ASCII、UTF-8和UTF-16等。
ASCII编码使用7位二进制表示128个字符，主要用于英文字符。
UTF-8是一种变长编码方式，能够表示全球范围内的字符，广泛应用于互联网。
UTF-16使用16位或32位表示字符，适用于需要处理大量非拉丁字符的场景。
2. Python中的字符串类型：
在Python 3中，字符串类型str表示Unicode字符，而bytes类型表示字节序列。
可以使用encode()方法将str转换为bytes，使用decode()方法将bytes转换为str。示例代码：
text = "Hello, 世界"
# 将str编码为bytes
encoded_text = text.encode('utf-8')
print("Encoded bytes:", encoded_text)
# 将bytes解码为str
decoded_text = encoded_text.decode('utf-8')
print("Decoded string:", decoded_text)
3. 常见字符编码格式：
- ASCII：适用于英文字符，使用7位二进制表示。
- UTF-8：变长编码，兼容ASCII，适用于多语言文本。
- UTF-16：使用16位或32位表示字符，适用于大量非拉丁字符。
- GB2312/GBK：主要用于简体中文字符编码。
4. 文件读写中的字符编码：
在读写文本文件时，指定正确的字符编码非常重要，以避免出现乱码。示例代码：
# 写入文件时指定编码
with open('example.txt', 'w', encoding='utf-8') as f:
    f.write("Hello, 世界")
# 读取文件时指定编码
with open('example.txt', 'r', encoding='utf-8') as f:
    content = f.read()
    print("File content:", content)
5. 网络通信中的字符编码：
在网络通信中，数据通常以字节形式传输，因此需要进行编码和解码操作。示例代码：
import socket
# 创建一个简单的TCP客户端
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('localhost', 8080))
message = "Hello, 服务器"
# 发送编码后的消息
client_socket.sendall(message.encode('utf-8'))
# 接收响应并解码
response = client_socket.recv(1024)
print("Received:", response.decode('utf-8'))
client_socket.close()
总结：
字符编码是处理文本数据的基础，理解不同编码格式及其应用场景对于编写高效的程序至关重要。
在Python中，正确使用编码和解码方法可以确保文本数据的正确处理和传输。
掌握文件读写和网络通信中的字符编码技巧，有助于避免常见的编码问题。
"""

# 示例代码
# 字符串编码与解码示例
text = "Hello, 世界"
# 将str编码为bytes
encoded_text = text.encode('utf-8')
print("Encoded bytes:", encoded_text)
# 将bytes解码为str
decoded_text = encoded_text.decode('utf-8')
print("Decoded string:", decoded_text)
# 文件读写中的字符编码示例
# 写入文件时指定编码
with open('example.txt', 'w', encoding='utf-8') as f:
    f.write("Hello, 世界")
# 读取文件时指定编码
with open('example.txt', 'r', encoding='utf-8') as f:
    content = f.read()
    print("File content:", content)
# 网络通信中的字符编码示例
import socket
# 创建一个简单的TCP客户端
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('localhost', 8080))
message = "Hello, 服务器"
# 发送编码后的消息
client_socket.sendall(message.encode('utf-8'))
# 接收响应并解码
response = client_socket.recv(1024)
print("Received:", response.decode('utf-8'))
client_socket.close()