"""
Description:
------------
    This contains a static Calculator class and exponent function

    Generate documentation by using:
    python -m pydoc -w "FILENAME"

    Run the server:
    python -m pydoc -b
"""

class Calculator:
    """
    Description:
    ------------
        This class performs basic math operations
        This is a static class and has not fields

    Methods:
    --------
        add(a, b):
            Computes the sum of two numbers
        sub(a, b):
            Computes the subraction of two numbers
        multiply(a):
            Computes the product of two numbers
        divide():
            COmputes the quotient of two numbers

    """

    def add(a: int, b: int) -> int:
        """
        Name:
        -----
            add

        Description:
        ------------
            Computes the sum of two numbers

        Parameters:
        -----------
            a (int) - This is the first number
            b (int) - This is the second number

        Returns:
        -----------
            int: Sum of a and b
        """        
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

    # print(Calculator.add.__doc__)
    # print(Calculator.__doc__)
