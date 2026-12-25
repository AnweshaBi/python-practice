# Task 4: Approximating e^x using a While Loop (Convergence & Tolerance)
#
# The Math:
# e^x = 1 + (x^1 / 1!) + (x^2 / 2!) + (x^3 / 3!) + ... + (x^n / n!)
#
# Your Mission:
# 1. Write a function approx_exp(x, tol=0.000001) using a default argument for tol.
# 2. Use a while loop to add terms (x^n / n!) to a running sum for n = 0, 1, 2...
#    Stop when the current term is smaller than tol.
#    (Hint: You can reuse factorial logic, or multiply the previous term by x / n).
# 3. Return two values in one return statement: (approximated_value, n_terms).
# 4. Unpack both returned values into two variables when calling the function.
# 5. Print the results for x = 1 (e is approx 2.71828...) and x = 2.


#way 1 using a factorial
def fact(n):
    total = 1
    for i in range(1,n+1):
        total *= i
    return total

def powpow(x,n):
    result = 1
    for _ in range(n):
         result *= x
    return result
#awesome from-scratch grit writing powpow, and just keep in your pocket that Python has a built-in exponent operator x ** n 
#when you don't need to build it manually

def approx_exp(x, tol = 0.000001):
    print("METHOD 1 - factorial and power")
    sum1 = 1
    n = 1
    while True:
        term = powpow(x,n)/fact(n)
        if tol > abs(term): #incase someone passes negative number as x
            break
        sum1 += term
        n += 1
    return (sum1, n)


#way 2 Using the O(1) approach
def approx_exp_o1(x, tol = 0.000001):
    flag = False
    if x < 0:
        x = abs(x)
        flag = True
    print("METHOD 2 - Mathematical Recurrence")
    sum2 = 1
    n = 1
    term2 = 1

    while True:
        term2 *= x/n
        if tol > term2: 
            break
        sum2 += term2
        n += 1
    if flag:
        sum2 = 1/sum2
    return (sum2, n)
        

#x = int(input("Enter the power of e:"))

x = float(input("Enter the power of e:")) #float gives more wide range like e^2.5 etc


print("Method 1")
approx_val, steps = approx_exp(x)
print("The value of e^", x, "is: ", approx_val)
print("The number of steps are : ", steps)

print("Method 2")
approx_val2, steps2 = approx_exp_o1(x)
print("The value of e^", x, "is: ", approx_val2)
print("The number of steps are : ", steps2)