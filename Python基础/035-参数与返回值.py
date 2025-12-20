"""
Python基础.035-参数与返回值 的 Docstring
在Python中，函数是组织代码的基本单位。函数可以接受参数并返回值，从而实现代码的复用和模块化。
理解函数的参数传递和返回值机制对于编写高效且可维护的代码非常重要。
1. 函数参数：
函数参数用于向函数传递数据。Python支持多种类型的参数传递方式：
- 位置参数（Positional Arguments）：按顺序传递给函数的参数。
- 关键字参数（Keyword Arguments）：通过参数名传递给函数的参数。
- 默认参数（Default Arguments）：在函数定义时为参数指定默认值。
- 可变参数（Variable-length Arguments）：允许传递任意数量的参数，使用*args和**kwargs。
示例代码：
def example_function(a, b=2, *args, **kwargs):
    print("Positional argument a:", a)
    print("Default argument b:", b)
    print("Variable-length positional args:", args)
    print("Variable-length keyword args:", kwargs)
example_function(1, 3, 4, 5, key1='value1', key2='value2')
2. 返回值：
函数可以通过return语句返回一个或多个值。返回值可以是任何数据类型，包括None。
示例代码：
def add_and_multiply(x, y):
    sum_result = x + y
    product_result = x * y
    return sum_result, product_result
result = add_and_multiply(3, 4)
print("Sum and Product:", result)
3. 参数与返回值的应用场景：
- 数据处理：通过函数参数传递数据进行处理，并返回结果。
- 模块化编程：将复杂任务拆分为多个函数，通过参数和返回值进行协作。
- 提高代码复用性：通过参数化函数实现不同的功能。
总结：
理解函数的参数传递方式和返回值机制是编写高效Python代码的关键。
通过合理设计函数的参数和返回值，可以提高代码的可读性和维护性。
"""

# 示例代码
# 函数参数示例
def example_function(a, b=2, *args, **kwargs):
    print("Positional argument a:", a)
    print("Default argument b:", b)
    print("Variable-length positional args:", args)
    print("Variable-length keyword args:", kwargs)
example_function(1, 3, 4, 5, key1='value1', key2='value2')
# 函数返回值示例
def add_and_multiply(x, y):
    sum_result = x + y
    product_result = x * y
    return sum_result, product_result
result = add_and_multiply(3, 4)
print("Sum and Product:", result)
# 参数与返回值的应用场景示例：数据处理
def process_data(data):
    processed = [x * 2 for x in data]
    return processed
data = [1, 2, 3, 4]
processed_data = process_data(data)
print("Processed Data:", processed_data)
# 参数与返回值的应用场景示例：模块化编程
def calculate_area(length, width):
    return length * width
def calculate_perimeter(length, width):
    return 2 * (length + width)
length = 5
width = 3
area = calculate_area(length, width)
perimeter = calculate_perimeter(length, width)
print("Area:", area)
print("Perimeter:", perimeter)