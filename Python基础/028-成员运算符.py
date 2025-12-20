"""
Python基础.028-成员运算符 的 Docstring
成员运算符用于检查一个值是否存在于一个序列（如字符串、列表、元组、字典或集合）中。
在Python中，主要使用以下两个成员运算符：
1. in 运算符：
in运算符用于检查一个值是否存在于序列中。如果存在，返回True；否则，返回False。
语法：
value in sequence
示例代码：
fruits = ['apple', 'banana', 'cherry']
if 'banana' in fruits:
    print("Banana is in the list.")
2. not in 运算符：
not in运算符用于检查一个值是否不存在于序列中。如果不存在，返回True；否则，返回False。
语法：
value not in sequence
示例代码：
fruits = ['apple', 'banana', 'cherry']
if 'orange' not in fruits:
    print("Orange is not in the list.")
3. 应用场景：
成员运算符常用于条件判断中，以确定某个元素是否属于某个集合。
示例代码：
username = "admin"
allowed_users = ['admin', 'user1', 'user2']
if username in allowed_users:
    print("Access granted.")else:
    print("Access denied.")
总结：
成员运算符是检查元素是否属于某个序列的便捷工具。
通过使用in和not in运算符，可以轻松实现对序列中元素的存在性检查，从而控制程序的逻辑流程。
"""

# 示例代码
# in运算符示例
fruits = ['apple', 'banana', 'cherry']
if 'banana' in fruits:
    print("Banana is in the list.")
# not in运算符示例
fruits = ['apple', 'banana', 'cherry']
if 'orange' not in fruits:
    print("Orange is not in the list.")
# 应用场景示例
username = "admin"
allowed_users = ['admin', 'user1', 'user2']
if username in allowed_users:
    print("Access granted.")
else:
    print("Access denied.")
# 字符串中的成员运算符示例
text = "Hello, welcome to Python programming."
if "Python" in text:
    print("The text contains the word 'Python'.")
if "Java" not in text:
    print("The text does not contain the word 'Java'.")
# 字典中的成员运算符示例
student_scores = {'Alice': 85, 'Bob': 92, 'Charlie': 78}
if 'Bob' in student_scores:
    print("Bob's score is:", student_scores['Bob'])
if 'David' not in student_scores:
    print("David's score is not available.")