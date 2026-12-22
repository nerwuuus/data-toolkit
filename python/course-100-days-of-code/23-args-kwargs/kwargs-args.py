def add(*args):
    a = 0
    for n in args:
        a += n
    return a

add(1, 2, 3, 4)



def calculate(n, **kwargs):
    n += kwargs['add']
    n *= kwargs['multiply']
    print(n)

calculate(2, add=3, multiply=5)

