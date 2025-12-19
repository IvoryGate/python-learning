"""
Python基础.009-常量 的 Docstring
在编程中，常量是指在程序运行过程中其值不会改变的变量。
虽然Python没有内置的常量类型，但可以通过命名约定和其他方法来模拟常量的行为。
1. 命名约定：
在Python中，通常使用全大写字母和下划线来命名常量，以表示该变量不应被修改。例如：
PI = 3.14159
MAX_CONNECTIONS = 100
2. 使用类或模块：
可以将常量定义在类或模块中，以便更好地组织和管理。例如：
# constants.py
PI = 3.14159
MAX_CONNECTIONS = 100
然后在其他文件中导入使用：
from constants import PI, MAX_CONNECTIONS
3. 使用枚举（Enum）：
Python的`enum`模块提供了一种定义常量集合的方式。使用枚举可以创建一组相关的常量。例如：
from enum import Enum
class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3
使用时可以通过名称或值来访问常量：
print(Color.RED)        # 输出: Color.RED
print(Color.RED.value)  # 输出: 1
总结：
虽然Python没有内置的常量类型，但通过命名约定、类/模块或枚举，可以有效地模拟常量的行为。
遵循这些约定有助于提高代码的可读性和维护性。
"""

# 示例代码
# 命名约定示例
PI = 3.14159
MAX_CONNECTIONS = 100
print("PI:", PI)
print("MAX_CONNECTIONS:", MAX_CONNECTIONS)
# 使用枚举示例
from enum import Enum
class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3
print("Color.RED:", Color.RED)
print("Color.RED的值:", Color.RED.value)
print("Color.GREEN:", Color.GREEN)
print("Color.GREEN的值:", Color.GREEN.value)
print("Color.BLUE:", Color.BLUE)
print("Color.BLUE的值:", Color.BLUE.value)
# 使用常量
def calculate_circumference(radius):
    return 2 * PI * radius
radius = 5
circumference = calculate_circumference(radius)
print("Circumference with radius", radius, "is:", circumference)