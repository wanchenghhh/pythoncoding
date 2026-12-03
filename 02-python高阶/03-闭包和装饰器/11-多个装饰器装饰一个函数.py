"""
  多个装饰器装饰一个函数
"""

"""
  例如 发表评论前 需要 先登录用户 再进行验证码验证 。
  实现步骤
    1: 先定义发表评论的函数
    2: 实现一个登录的装饰器
    3: 实现一个验证码的装饰器
    4: 
     传统调用  
        嵌套的调用 
         谁先增强 谁写到外面 
         check_login(check_code(comment))
         先登录校验 后验证码校验 执行原函数
     语法糖调用   
        同时修饰函数,谁写上面谁先调用 

  多个装饰器装饰作用是什么？
"""


# 登录校验装饰器
def check_login(fn_name):
    def login():
        print('登录校验.....')
        fn_name()

    return login


# 验证码装饰器
def check_code(fn_name):
    def code():
        print('验证码校验...')
        fn_name()

    return code


@check_login
@check_code
def comment():
    print('发表评论...探店猴币多,真假厨子说')


# 传统方式
c = check_login(check_code(comment))
c()


print("===================")
comment()