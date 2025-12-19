"""
Python基础.014-字典列表的混合嵌套 的 Docstring
在Python中，字典和列表是两种常用的数据结构。
它们可以相互嵌套，形成复杂的数据结构，以满足不同的需求。
嵌套指的是在一个数据结构中包含另一个数据结构，而混合嵌套则是指在同一个数据结构中同时包含字典和列表。
1. 字典嵌套列表：
字典可以包含列表作为其值。这种结构常用于表示具有多个属性的对象。
示例代码：
person = {
    "name": "Alice",
    "age": 30,
    "hobbies": ["reading", "traveling", "swimming"]
}
print(person["hobbies"][0])  # 输出: reading
2. 列表嵌套字典：
列表可以包含字典作为其元素。这种结构常用于表示多个对象的集合。
示例代码：
people = [
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 35}
]
print(people[1]["name"])  # 输出: Charlie
3. 混合嵌套：
可以在同一个数据结构中同时使用字典和列表，形成更复杂的嵌套结构。
示例代码：
data = {
    "employees": [
        {"name": "David", "skills": ["Python", "Java"]},
        {"name": "Eva", "skills": ["C++", "JavaScript"]}
    ],
    "company": "TechCorp"
}
print(data["employees"][0]["skills"][1])  # 输出: JavaScript
通过嵌套和混合嵌套，Python的字典和列表可以灵活地表示复杂的数据关系，方便数据的存储和访问。
"""

# 示例代码
# 字典嵌套列表
person = {
    "name": "Alice",
    "age": 30,
    "hobbies": ["reading", "traveling", "swimming"]
}
print("字典嵌套列表 - 第一个爱好:", person["hobbies"][0])  # 输出: reading
# 列表嵌套字典
people = [
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 35}
]
print("列表嵌套字典 - 第二个人的名字:", people[1]["name"])  # 输出: Charlie
# 混合嵌套
data = {
    "employees": [
        {"name": "David", "skills": ["Python", "Java"]},
        {"name": "Eva", "skills": ["C++", "JavaScript"]}
    ],
    "company": "TechCorp"
}
print("混合嵌套 - 第一个员工的第二个技能:", data["employees"][0]["skills"][1])  # 输出: JavaScript