r'''
In ML and linear algebra, you rarely work with single variables; you work with arrays of numbers. Today, you are going to create your first dataset from scratch and write an algorithm to find its statistical mean.

The Math:
The formula for a mean ($\mu$) is the sum of all elements divided by the total number of elements.

The Code:
Stay in Notepad. Do not use Python's built-in sum() function or any math libraries. You are going to build the algorithm manually.

Look up how to create an empty List [] in Python and how to use .append() to add items to it.

Write a loop that generates 500 random integers (pick any range, like 1 to 100) and appends each one to your list. This is your dataset.

Write a second loop that traverses your new list item by item, keeping a running tally of the total sum.

Calculate and print the final mean.
'''

import random
data= [random.randint(1, 444) for _ in range(500)]

#way 1
list1 = []

for _ in range(500):
    list1.append(random.randint(1, 444))

sum1 = 0

for i in list1:
    sum1 += i

mean1 = sum1/len(list1)

print("The required mean is (using the Two-Pass Method):", mean1)

r'''
The Trap — Never Name Variables list or sum:
In Python, list and sum are built-in keywords. When you write list = [] and sum = 0, you overwrite Python's internal definitions for the rest of that file. If you later tried to call list("abc") to convert a string to a list, Python would crash with a TypeError.'''

#way 2 
list2 = []
sum2 = 0

for _ in range(500):
    n = random.randint(1, 444)
    list2.append(n)
    sum2 += n

mean2 = sum2/len(list2)

print("The required mean is (Single Pass Method):", mean2)


#way 3
# Incremental Mean Formula: Welford's Running Mean formula
# mu_k = mu_(k-1) + (x_k - mu_(k-1)) / k
mean3 = 0

for i in range(1, 501):
    n = random.randint(1, 444)
    diff = n - mean3
    mean3 = mean3 + (diff/i)
print("The required mean is (using Welford's Running Mean formulae): ", mean3)

#way 3 version 2 (using the enumerate)
mean4 = 0
for i, n in enumerate(data, start=1):
    diff = n - mean4
    mean4 = mean4 + (diff/i)

print("The required mean is (using Welford's Running Mean formulae and enumeration): ", mean4)

# ==============================================================================
# NOTES: INCREMENTAL MEAN (WELFORD'S RUNNING MEAN)
# Formula: mu_k = mu_(k-1) + (x_k - mu_(k-1)) / k
# ==============================================================================
#
# 1. CONCRETE EXAMPLE (3 Test Scores: 10, 20, 30)
#    - Test 1 (k = 1, score = 10):
#        Old mean = 0 | Difference = 10 - 0 = 10
#        Share across 1 test: 10 / 1 = +10  -->  New mean = 0 + 10 = 10
#    - Test 2 (k = 2, score = 20):
#        Old mean = 10 | Difference = 20 - 10 = +10
#        Share across 2 tests: +10 / 2 = +5  -->  New mean = 10 + 5 = 15
#    - Test 3 (k = 3, score = 30):
#        Old mean = 15 | Difference = 30 - 15 = +15
#        Share across 3 tests: +15 / 3 = +5  -->  New mean = 15 + 5 = 20
#    Result: Matches (10 + 20 + 30) / 3 = 20 without storing old scores.
#
# 2. PHYSICAL INTUITION: "SHARING THE SURPLUS"
#    - Imagine 4 stacks of blocks, each 10 blocks tall (old mean = 10).
#    - A 5th stack arrives with 15 blocks (new value = 15).
#    - Surplus = 15 - 10 = 5 extra blocks.
#    - Deal those 5 extra blocks equally across all 5 stacks (5 / 5 = +1 each).
#    - Every stack is now 11 blocks tall (new mean = 11).
#
# 3. WHY DIVIDE BY k?
#    - Early on (k is small, e.g. k = 2): 1 new score shifts 1/2 of the average.
#    - Later on (k is large, e.g. k = 100): 1 new score is split 100 ways (1/100),
#      so it barely nudges the established average.
# ==============================================================================
