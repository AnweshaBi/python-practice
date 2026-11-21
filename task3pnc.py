'''
TASK 3
nPr Calculator (Step 1.1 & 1.3 Practice)
You are going to rewrite your factorial engine using a for loop (no function calling itself!) and then use it as a building block to calculate Permutations and Combinations.

 
The Code (in Notepad):

Write a function fact_loop(n) that does not call itself. Instead:

Create a variable result = 1 inside the function.

Write a for loop: for i in range(1, n + 1):

Inside the loop, multiply result by i and save it back into result (just like you did cnt += 1 in Task 1, except now with multiplication *=!).   

Return result. (Notice how if n is 0, range(1, 1) won't run at all and it automatically returns 1!)

Below that, write a second function that takes two inputs: def calculate_nCr(n, r):.

Inside calculate_nCr(n, r), call your fact_loop function three times—for n, r, and n - r—to compute the combination formula and return the answer. (Tip: Use // instead of / for division in Python so it gives you a clean integer like 10 instead of a decimal float like 10.0).

Bonus (if you want): Add a calculate_nPr(n, r) function too!
'''

def fact_loop(n):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result

def calc_nCr(n, r):
    result = fact_loop(n) // (fact_loop(r) * fact_loop(n - r))
    return result

def calc_nPr(n, r):
    return calc_nCr(n, r) * fact_loop(r)

n,r = map(int, input("Enter the values of n and r : ").split()) #learned a new thing taking multiple inputs in one line

print(n,"C",r," = ", calc_nCr(n, r), sep="")
print(f"{n}P{r} = {calc_nPr(n,r)}")
