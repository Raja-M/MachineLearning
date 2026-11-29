# For efficiency reasons, each module is only imported once per interpreter session. 
# Therefore, if you change your modules, you must restart the interpreter – or, 
# if it’s just one module you want to test interactively, use importlib.reload(), e.g. import importlib; importlib.reload(modulename).

def fib(n):
    """Return the nth Fibonacci number."""
    a, b = 0, 1
    while a < n:
        print(a, end=' ')
        a, b = b, a + b
    print()
def fib2(n):
    """Return the nth Fibonacci number."""
    result = []
    a, b = 0, 1
    while a < n:
        result.append(a)
        a, b = b, a + b
    return result

import sys
fib(int(sys.argv[1]))

# if __name__ == "__main__":
#     import sys
#     print(sys.argv)
#     if len(sys.argv) > 1:
#         fib(int(sys.argv[1]))
