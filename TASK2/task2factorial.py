'''
TASK 2 
When you calculate a combination like 5C3 on paper, you expand the factorials: $5! / (3! \times 2!)$. Today, you are going to write the engine that calculates that factorial from scratch.The Math:$5! = 5 \times 4 \times 3 \times 2 \times 1 = 120$The Code:
Stay in Notepad. Do not use Python's built-in math.factorial() function.Create a function called calculate_factorial(n).Inside that function, set up a starting variable (e.g., total = 1).Write a for loop that multiplies total by every number from 1 up to n. (Hint: look up how the range() function can take a start and stop number, like range(1, n + 1)).return the final total.Outside the function, test it by printing calculate_factorial(5) and calculate_factorial(7).
Solution:
'''

'''
def count_fact(n):
    if n > -1 and n <= 1:
        return 1
    return count_fact(n-1) * n

n = int(input("Enter the number whose factorial you want to find: "))
print("The factorial of ", n, " is ", count_fact(n))
'''


'''
In pure math, $n! = n \times (n-1)!$ is perfection. In computer memory, every time count_fact(n) calls count_fact(n-1), Python has to pause the current function and stack a new one on top of its memory (the Call Stack). If you run your script right now and enter 1000, Python will crash with a RecursionError because the stack runs out of space. Furthermore, in Machine Learning, when we update weights or multiply values across data points, we almost always use iterative loops so we don't blow up the computer's RAM.
'''

def count_fact(n):
    total = 1
    '''if(n > -1 and n <= 1):
        return total  #optional'''
    for i in range(1, n+1):
        total *= i
    return total

n = int(input("Enter the number whose factorial you want to find: "))
if n < 0:
    print("Enter a positive number :)")
else:
    print(n, "! is ", count_fact(n))


