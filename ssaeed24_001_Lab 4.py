'''
-------------------------------------------------------------------------------
Name: <your name>
Partner name: <first and last name of your partner> 
Assignment: Lab 4
Due Date: <today's date here>
-------------------------------------------------------------------------------
Honor Code Statement: I received no assistance on this assignment that
violates the ethical guidelines set forth by the professor and class syllabus.
-------------------------------------------------------------------------------
Comments and Assumptions:
    Use operators such as +,-,*,/,**,etc. as needed
    The following data types and their casting functions may be used: int, float, str
    You may NOT import any modules (such as Math)
    You may NOT use any other programming element that has not been covered in class
-------------------------------------------------------------------------------

'''

#PART 1: Complete the Program (4 pts)
#NOTE: TEST YOUR FUNCTIONS!!!!!

#Task 1
def add_to_this(top):
    x = 1
    sum = 0
    while (x <= top):
        sum += x
        x += 1
    return sum


#Task 2
def exp_by_hand(base, exp):
    next_exp = 1
    result = 1
    while (next_exp <= exp):
        result = base**next_exp
        next_exp += 1
    return result

#PART 2: Write Your Own Looping Functions (5 pts) 

#Task 3
def is_div_by3(integer):
    if integer %3 == 0:
        return True
    else:
        return False

#Task 4

def count_div3(integer):
    div_int = integer/3
    div_int = int(div_int)
    return div_int




