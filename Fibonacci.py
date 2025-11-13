"""
The Fibonacci series is a sequence where each number is the sum of the two preceding ones,
typically starting with \(0\) and \(1\). The sequence begins \(0,1,1,2,3,5,8,13,...\) and continues infinitely.
The mathematical formula is represented as \(F(n)=F(n-1)+F(n-2)\), with the initial conditions \(F(0)=0\) and \(F(1)=1\).
"""

# Iteration - value
#   0           0
#   1           1
#   2           1
#   3           2
#   4           3
#   5           5
#   6           8

def fibonacci(limit):
    second_previous = 0
    previous = second_previous
    increment = 1
    for i in range(limit):
        current_value = previous + second_previous
        print(current_value)
        if i == 0:
            current_value += increment
        second_previous = previous
        previous = current_value



fibonacci(6)

