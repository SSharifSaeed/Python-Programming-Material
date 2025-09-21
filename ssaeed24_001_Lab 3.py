'''
-------------------------------------------------------------------------------
Name: <Sharif Saeed>
Partner name: <first and last name of your partner> 
Assignment: Lab 3
Due Date: end-of-today <insert date>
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

#Part 1 -- Understanding Branching 

def branches_function():
    x = 1
    result = True
    if ((x < 0) and (x != 0)):
        result = False
    return result

'''
Run the function above. What does it always return? Why?

#False because whenever the code runs the value is always 1. Therefore when the code runs the return value for result is always false

Change the function so that it will always return true. Explain what you changed and why it will now always return True.

#I swapped the values of result such that the value of result is True instead of being False in the beginning.

'''

#Part 2 -- Writing Code with Branching

def textbook_price(student_classification,number_of_weeks,total_textbook_cost,promocode,taxrate):
    student_classification = str(student_classification)
    number_of_weeks = int(number_of_weeks)
    total_textbook_cost = int(total_textbook_cost)
    promocode = str(promocode)
    taxrate = int(taxrate)
    
    if number_of_weeks <= 2:
        discount = 0.10
    elif number_of_weeks == 1:
        discount = 0.05
    else:
        discount = 1
    if student_classification == 'senior':
        student_discount = 0.03
    elif student_classification == 'freshman' or 'sophomore' or 'junior':
        student_discount = 1
    else:
        return 'student classification is not valid'
    if promocode == 'PATRIOTPRIDE2023':
        dollar_off = 10
    else:
        dollar_off = 0
    if total_textbook_cost >= 500:
        txt_discount = 0.20
    total_discount = discount+student_discount
    total_cost = (total_textbook_cost - (total_textbook_cost*total_discount))-dollar_off
    total_cost = total_cost + (total_cost*(taxrate/100))
    total_cost = round(total_cost, 2)
    return 'The total cost of your textbooks is $',total_cost
    
    
    

