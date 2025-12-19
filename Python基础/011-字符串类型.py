"""
Python基础.011-字符串类型 的 Docstring
字符串是Python中用于表示文本数据的数据类型。字符串由一系列字符组成，可以使用单引号（'）、双引号（"）或三引号（'''或\"""）来定义。
字符串在Python中是不可变的，这意味着一旦创建，字符串的内容不能被修改。
创建字符串的示例：
s1 = 'Hello'
s2 = "World"
s3 = '''This is a multi-line
string.'''
字符串的常用操作包括连接、重复、切片和格式化。例如：
# 连接字符串
greeting = s1 + ' ' + s2  # 结果: 'Hello World'
# 重复字符串
repeat = s1 * 3  # 结果: 'HelloHelloHello'
# 切片字符串
substring = greeting[0:5]  # 结果: 'Hello'
# 格式化字符串
name = "Alice"
formatted = f"Hello, {name}!"  # 结果: 'Hello, Alice!'
字符串还提供了许多内置方法，用于处理和操作字符串，如lower()、upper()、strip()、replace()、split()等。例如：
s = "  Hello, World!  "
print(s.lower())        # 输出: '  hello, world!  '
print(s.upper())        # 输出: '  HELLO, WORLD!  '
print(s.strip())       # 输出: 'Hello, World!'
print(s.replace("World", "Python"))  # 输出: '  Hello, Python!  '
print(s.split(","))    # 输出: ['  Hello', ' World!  ']
总结：
- 字符串是用于表示文本数据的数据类型。
- 可以使用单引号、双引号或三引号定义字符串。
- 字符串是不可变的。
- 提供了多种操作和内置方法来处理字符串。
理解字符串类型及其操作对于有效地使用Python进行文本处理非常重要。
"""

# 示例代码
# 创建字符串
s1 = 'Hello'
s2 = "World"
s3 = '''This is a multi-line
string.'''
print(s1)
print(s2)
print(s3)
# 字符串操作
# 连接字符串
greeting = s1 + ' ' + s2
print(greeting)  # 输出: 'Hello World'
# 重复字符串
repeat = s1 * 3
print(repeat)  # 输出: 'HelloHelloHello'
# 切片字符串
substring = greeting[0:5]
print(substring)  # 输出: 'Hello'
# 格式化字符串
name = "Alice"
formatted = f"Hello, {name}!"
print(formatted)  # 输出: 'Hello, Alice!'
# 字符串内置方法
s = "  Hello, World!  "
print(s.lower())        # 输出: '  hello, world!  '
print(s.upper())        # 输出: '  HELLO, WORLD!  '
print(s.strip())       # 输出: 'Hello, World!'
print(s.replace("World", "Python"))  # 输出: '  Hello, Python!  '
print(s.split(","))    # 输出: ['  Hello', ' World!  ']
# 输出类型
print(type(s1))  # 输出: <class 'str'>
print(type(greeting))  # 输出: <class 'str'>
print(type(formatted))  # 输出: <class 'str'>
print(type(substring))  # 输出: <class 'str'>
# 验证字符串不可变性
original = "Hello"
modified = original.replace("H", "J")
print("Original:", original)  # 输出: Original: Hello
print("Modified:", modified)  # 输出: Modified: Jello