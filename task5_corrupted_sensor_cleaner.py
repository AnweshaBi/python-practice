# ==============================================================================
# Task 5: The Corrupted Sensor Cleaner & Moving Average (n = 3 Ways)
# ==============================================================================
#
# The Scenario:
# Real-world datasets are messy. Imagine a sensor logs daily temperatures into a
# list, e.g.:
#   raw_data = [22, 24, -999, 25, 23, 0, 26, 28, -50, 27, 29, 30]
# Any value <= 0 is a corrupted sensor reading. After cleaning it, ML models
# smooth out noise using a Moving Average of window size k (for k = 3, you
# compute the mean of elements, then, then,
# producing a new list of length N - k + 1).
#
# ------------------------------------------------------------------------------
# Part 1 — Clean the Data:
# ------------------------------------------------------------------------------
# 1. Write a function clean_data(raw_list) that builds and returns a cleaned
#    list, explicitly using `continue` to skip corrupted values (<= 0).
# 2. The Scope Experiment:
#    - Look up Local vs. Global variable scope in Python.
#    - Declare `bad_count = 0` outside your function, try doing `bad_count += 1`
#      inside the function, and observe the exact error Python throws.
#    - Figure out both:
#        (a) How the `global` keyword forces it to work.
#        (b) How to redesign your function so you don't need `global` at all
#            (cleanly returning the count instead).
#
# ------------------------------------------------------------------------------
# Part 2 — Moving Average (List Indexing & Slicing — The n = 3 Ways Challenge):
# ------------------------------------------------------------------------------
# Write moving_average(data, k=3) that takes your cleaned list and window size
# k, returning a list of window means. Solve this in 3 distinct ways:
#
# - Way 1: Pure indexing with nested loops (O(N * k) time).
# - Way 2: Using Python List Slicing (data[start:end]) — look up how slicing
#          works, including negative indices like data[-1].
# - Way 3 (The Boss Level): An O(N) mathematical trick that computes every new
#          window sum in O(1) time — without ever re-adding the overlapping
#          middle elements! (Hint: think about what leaves the window on the
#          left and what enters on the right, just like your recurrence trick
#          in e^x.)
#
# 3. Test all your methods on the same cleaned list and verify their outputs
#    match.
# ==============================================================================


import random
bad_count = 0     #global varaiable

#Part 1 — Clean the Data:
def clean_data(raw_list):
    global bad_count
    bad_local = 0
    clean_list = []
    for i in raw_list:
        if i > 0 :
            clean_list.append(i)
        else :
            bad_count += 1
            bad_local += 1
            continue
    return clean_list, bad_count, bad_local


# we can do this too 
#for i in raw_list:
#    if i <= 0:
#        bad_count += 1
#        bad_local += 1
#        continue
#    clean_list.append(i)


#Part 2 — Moving Average (List Indexing & Slicing — The n = 3 Ways Challenge):

#Way 1 (O(N * k))
def moving_average(data, k=3):
    if k <= 0:
        raise ValueError("Window size k must be positive")
    if len(data) < k:
        return []
    sum1 = 0
    avg_list = []
    for i in range(len(data) - k + 1):
        j = i
        while j < i + k:
            sum1 += data[j]
            j += 1
        avg_list.append(sum1/k)
        sum1 = 0
    return avg_list

#Way 2 Using Python List Slicing
def moving_average2(data, k=3):
    if k <= 0:
        raise ValueError("Window size k must be positive")
    if len(data) < k:
        return []
    avg_list = []
    for i in range(len(data)- k + 1):
         avg_list.append(sum(data[i:i+k])/k)
    return avg_list

#Way 3 O(N)
def moving_average3(data, k=3):
    if k <= 0:
        raise ValueError("Window size k must be positive")
    if len(data) < k:
        return []
    avg_list = [] 
    sum3 = 0
    for i in range(k):
        sum3 += data[i]
    avg_list.append(sum3/k)
    for i in range(len(data) - k):
        sum3 = sum3 - data[i] + data[i+k]
        avg_list.append(sum3/k) 
    return avg_list      
        
    
    

list1 = []

for _ in range(10):
    list1.append(random.randint(-400, 400))

list1, bad_count_g, bad_count_l = clean_data(list1)
print("cleaning the data:\n", list1)
print("bad count (global):", bad_count_g, " bad count (local):", bad_count_l)

list2 = moving_average(list1)
print("Using the Way 1 (O(N * k)): ", list2)

list3 = moving_average2(list1)
print("Using the Way 2 Using Python List Slicing: ", list3)

list4 = moving_average3(list1)
print("Using the Way 3 O(N): ", list4)


print("All match ? ", list2 == list3 == list4)


