
class Animal:
    def run(self):
        print("animal is running")
    def sleep(self):
        print('sleep')
    def eat(self):
        print('eat')

#实例化一个对象
dog=Animal()

#通过dog对象去访问类中定义的方法
dog.run()
dog.sleep()
dog.eat()
cat=Animal()
cat.run()


class Phone:
    def turnon(self):
        print(f'self is {self}')
        print(f'{self} turn on')

    def turnoff(self):
        print('turn off')

    def photo(self):
        print('photo')

phone1=Phone()

phone1.turnon()

huawei=Phone()
huawei.turnon()



