def outer():
    a = 100
    def inner():
        nonlocal a
        a += 1
        return a
    return inner

f = outer()
f()
f()
f()






def make_counter(init_count):
    count = init_count
    def add():
        nonlocal count
        count += 1
        return count
    return add

c1 = make_counter(0)
c2 = make_counter(10)
print(c1())
print(c1())
print(c2())
print(c1())