'''
-------------------------------------------------------------------------------
Name: <Sharif Saeed>
Partner name: <first and last name of your partner> 
Assignment: Lab 5
Due Date: 9/29
-------------------------------------------------------------------------------
Honor Code Statement: I received no assistance on this assignment that
violates the ethical guidelines set forth by the professor and class syllabus.
-------------------------------------------------------------------------------
Comments and Assumptions:
   -You may use all operators, tools, and other Python statemetns covered during the s
    semester thus far, up to and including for loops (except while loops) 
    -You may NOT import any modules (such as Math)
    -You may NOT use any other programming element that has not been covered in class
    -You may NOT use while loops, unless indicated!
-------------------------------------------------------------------------------

'''
'''
Part 1 -- understanding for loops
#complete the function below by filling in the blanks

Task 1

takes an integer as the parameter and calculates the product of all the numbers
from 3 up to (and including) the number given. If the number given is less than 3,
returns “Number is too small. Please provide a number that is 3 or greater.”
'''
# calc_product1(): calculates the product from 3 to a given number
#                  using a FOR-loop
#################################################################
def calc_product1(num):
    product = 1
    next_val = 3
    if num < 3:
        return "Number is too small."
    while next_val <= (num):
        product = product * next_val
        next_val += 1
    return product


# calc_product2(): calculates the product from 3 to a given number
#                  using a FOR-loop
#################################################################
def calc_product2(num):
    product = 1
    if num < 3:
        return "Number is too small."
    for i in range(3, num+1):
        product = i * product
    return product


# Tests of calc_product
#print(calc_product(4)  #result: 12 
#print(calc_product(7)  #result: 2520


#Part 2 -- more for-loops!
#################################################################
#Task 2

def sum_evens (L):
    sum = 0
    for even in L:
        if (even % 2) == 0:
            sum += even
    return sum


#Task 3
def in_list(list,name):
        if name in list:
            return list.index(name)
        else:
            return name + ' could not be found.'
            







