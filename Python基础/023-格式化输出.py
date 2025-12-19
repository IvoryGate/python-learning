"""
Python基础.023-格式化输出 的 Docstring
在Python中，格式化输出是指以特定的格式将数据输出到屏幕或文件中。
Python提供了多种方式来实现格式化输出，常用的方法包括百分号（%）格式化、str.format()方法和f字符串（f-strings）。
1. 百分号（%）格式化：
这是Python中较早的一种格式化输出方法，类似于C语言中的printf语法。使用%符号来指定格式化的类型。
示例代码：
name = "Alice"
age = 30
print("姓名: %s, 年龄: %d" % (name, age))  # 输出: 姓名: Alice, 年龄: 30
2. str.format()方法：
这是Python 2.7及以上版本推荐使用的格式化方法。
通过在字符串中使用花括号{}作为占位符，然后调用字符串的format()方法来传递值。
示例代码：
name = "Bob"
age = 25
print("姓名: {}, 年龄: {}".format(name, age))  # 输出:  姓名: Bob, 年龄: 25
3. f字符串（f-strings）：
这是Python 3.6及以上版本引入的一种更简洁的格式化方法。通过在字符串前加上字母f，然后在花括号{}中直接引用变量。
示例代码：
name = "Charlie"
age = 28
print(f"姓名: {name}, 年龄: {age}")  # 输出: 姓名: Charlie, 年龄: 28
4. 格式化选项：
在格式化输出中，可以使用各种选项来控制输出的宽度、对齐方式、小数点精度等。例如：
示例代码：
number = 3.14159
print("默认格式: {}".format(number))               # 输出: 默认格式: 3.14159
print("指定小数点后两位: {:.2f}".format(number))  # 输出: 指定小数点后两位: 3.14
print("右对齐，宽度10: {:>10}".format(number))   # 输出: 右对齐，宽度10:      3.14159
print("左对齐，宽度10: {:<10}".format(number))   # 输出: 左对齐，宽度10: 3.14159     
总结：
- Python提供了多种格式化输出的方法，包括百分号（%）格式化、str.format()方法和f字符串（f-strings）。
- 可以使用各种格式化选项来控制输出的样式。
- 选择合适的格式化方法可以提高代码的可读性和维护性。
理解和掌握格式化输出对于编写清晰、专业的Python代码非常重要。
"""

# 示例代码
# 百分号（%）格式化示例
name = "Alice"
age = 30
print("姓名: %s, 年龄: %d" % (name, age))  # 输出: 姓名: Alice, 年龄: 30
# str.format()方法示例
name = "Bob"
age = 25
print("姓名: {}, 年龄: {}".format(name, age))  # 输出:  姓名: Bob, 年龄: 25
# f字符串（f-strings）示例
name = "Charlie"
age = 28
print(f"姓名: {name}, 年龄: {age}")  # 输出: 姓名: Charlie, 年龄: 28
# 格式化选项示例
number = 3.14159
print("默认格式: {}".format(number))               # 输出: 默认格式: 3.14159
print("指定小数点后两位: {:.2f}".format(number))  # 输出: 指定小数点后两位: 3.14
print("右对齐，宽度10: {:>10}".format(number))   # 输出: 右对齐，宽度10:      3.14159
print("左对齐，宽度10: {:<10}".format(number))   # 输出: 左对齐，宽度10: 3.14159