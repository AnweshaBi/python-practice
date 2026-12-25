'''
TASK 1
The Math (Pen & Paper):
Calculate the theoretical probability of getting exactly 3 heads when you flip a fair coin 5 times. You already know the combinatorial logic for this: you need to choose 3 specific outcomes out of 5, which means calculating 5C3, and multiplying it by the probability of those specific independent events. Write that theoretical percentage down.

The Code (Python):
Don't look up a tutorial. Just use your raw logic and the basic Python you already know.

Write a script that simulates flipping 5 coins. (Hint: the random.choice() or random.randint() function is all you need).

Count how many heads you got in that set of 5 flips.

Now, put that inside a loop and run that 5-coin simulation 100,000 times.

Keep a running tally of how many times the outcome was exactly 3 heads.

Print out the final simulated percentage and compare it to your handwritten 5C3 math.

'''
#solution:

import random

# print(random.choice(('T', 'H')))

''' cnt = 0

for _ in range(5):
    r=random.choice(('T', 'H'))
    print(r, end = '\t')
    if r == 'H':
        cnt += 1
print("\nNo of head is ", cnt) '''

def count_head():
    cnt = 0
    
    for _ in range(5):
        r= random.choice(('T', 'H'))
        if r == 'H':
            cnt += 1
    return cnt==3


cnt = 0
for _ in range (10000):
    if(count_head()):
        cnt += 1
p = (cnt/100)
print("The percentange of probability is ", p)
   