
class Calculator:

    def add(a: int, b: int) -> int:
        return a + b

    def sub(a: int, b: int) -> int:
        return a - b
    
    def multiply(a: int, b: int) -> int:
        return a * b
    
    def divide(a: int, b: int) -> int:
        if b == 0:
            raise ZeroDivisionError ('Division by zero')
        return a / b

def exponent(a: int, b: int) -> int:
        return a ** b

if __name__ == '__main__':
    calc = Calculator()
    print(Calculator.add(3, 5))
    print(Calculator.sub(3, 5))
    print(Calculator.multiply(5, 2))
    print(Calculator.divide(3, 5))

    print(Calculator.add.__doc__)
    print(Calculator.__doc__)
