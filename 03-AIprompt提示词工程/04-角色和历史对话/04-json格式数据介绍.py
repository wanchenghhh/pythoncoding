"""
json和字典的转换

 json格式数据介绍
    json全称是JavaScript Object Notation，是一种轻量级的数据交换格式。
      是一种数据交换格式，独立于语言！！！
    在我们python体现的形式一个 json字符串！！
   主要两种格式 :

      json对象格式   =======>Python 字典
      {
          'key': 'value',
          "key2": 2,
          "key3": true
      }
      json数组格式   =======>Python 列表里面存储多个字典
      [
          {},
          {}
      ]
   字典/列表  转换json  json.dumps(字典/列表, ensure_ascii=False)
   json字符串转换为字典/列表  json.loads(json字符串)

"""
# 需要一个 json模块
import json
# 1: 字典转换成json字符串
dict1 = {
    "name":"徐坤",
    'age': 20,
    'gender': '男'
}
print(type(dict1))
# 转换成json字符串
json_str = json.dumps(dict1, ensure_ascii=False)# ensure_ascii=False: 确保中文不被转义
print(json_str)
print(type(json_str))

# 列表(字典) 转换 json数组
list1=[
    {"name":"徐坤", "age": 20},
    {"name":"张三", "age": 21},
    {"name":"李四", "age": 22}
]
json_arr_str = json.dumps(list1, ensure_ascii=False)
print(json_arr_str)
print(type(json_arr_str))
print("="*300)

# 定义json字符串
str1='{"name":"徐坤", "age": 20, "gender": "男"}'
str2=('[{"name":"菜", "age": 22, "gender": "女"},'
      '{"name":"张三", "age": 23, "gender": "男"}]')

# 转换为字典  json.loads(json字符串)
one = json.loads(str1)
print(one)
print(type(one))
two = json.loads(str2)
print(two)
print(type(two))
