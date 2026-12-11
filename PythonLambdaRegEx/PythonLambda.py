# A Python lambda function is a small, anonymous function defined in a single line without a def statement

def square(x):
    return x ** 2

def operation(a, b, c = 0):
    if c != 0:
        return (a + b + c) / c
    return a * b

if __name__ == '__main__':
    y = square(3)
    print(y)

    a = lambda x : x ** 2
    print(a(3))

    ## multiple arguments
    b = lambda x, y : x * y
    print(b(3, 5))

    ## convert to upper
    upper = lambda str: str.upper()
    print(upper('Sheridan'))
    
    # print in lambda expression
    greet = lambda name: print('Hello', name)
    greet('Bob')

    ## list comprehension
    print('list comprehension')
    is_even_list = [lambda arg = x: arg * 10 for x in range(1, 5)]
    # is_even_list = [lambda x: x * 10 for x in range(1, 5)]

    # iterate on each lambda function
    # # and invoke the function to get the calculated value
    print(is_even_list)
    for item in is_even_list:
        print(item())
    
    # check even
    isEven = lambda x : x % 2 == 0
    print(isEven(7))

    # Find max
    max = lambda a, b : a if(a > b) else b
    print('The max: ', max(6, 2))
    max = (lambda a, b : a if(a > b) else b)(5,2)
    print('The max: ', max)

    # passing argument value as function argument
    d = (lambda x : x * 2)(4)
    print (d)

    # default value or named argument
    print((lambda a, b, c = 10: a + b + c)(3, 5))
    print((lambda a, b, c = 10: a + b + c)(3, 5, 20))

    # variable list arguments
    print((lambda *args: sum(args))(4, 5, 2, 6))

    print((lambda x: x % 5)(4))

    print('MAP')
    values = [5, 4, 7, 2, 8]
    print(list(map(lambda x: x >= 5, values)))

    print((lambda a, b, c = 0: (a + b + c)/c if c != 0 else (a * b))(2, 8, 9))
    print(operation(2, 8, 9))

    lst = ["Sheridan", "Python"]
    print(list(map(lambda w: f"Hello from {w}!", lst)))

    def compute(self, a: int, b: int) -> int:
        c = int(input('Enter a number: '))
        if c == 0:
            raise ZeroDivisionError ('Division by zero')
        return (a + b) / c
    
