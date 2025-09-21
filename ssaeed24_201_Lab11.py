'''
-------------------------------------------------------------------------------
Name: <Sharif Saeed>
Partner name: <Stephen Doudaklian> 
Assignment: Lab 11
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

'''
PART 1 -- Identifying Exceptions

Partner A:

sum_of_items errors:
    
   # Possibiltiy of index error, due to if i is large and the index
    # of i doesn't exist in lst (lst[i] is the problem)


feet_to_miles errors:
    
    # SyntaxError, it is missing a parenthesis at the end of '(1/5280' <-

Partner B:

square_area errors:

1 #finds the area of a square of a given length
2 #assume length is integer or float
3 def square_area(length):
4 area = length**2
5 result = 'The area of a square with a side length of ' + length + ' is ' + area
6 return result

    #write explanation here: The code is right however when you get to number 5 the value type must be a string if you want to add it with the other characters
    TypeError length and area must be a str not int
    
dict_search errors: 

1 #function takes a dictionary and an item and searches the keys
2 #of dictionary for the item. If item is there, it returns the
3 #value of that key.
def dict_search(my_dict, item):
    if item in my_dict:
    result = _dict[item]
    return result

    #write explanation here When it says result = _dict[item] the programmer wrote the name of the dictionary wrong. it is supposed to be my_dict.
    NAMEERROR for _dict _dict is not defined.
    
'''
#PART 2 -- Writing Exceptions 
#Write code for the programming task here

def calculate_decimal(lst, numer_index, denom_index):
    try:

        numer = lst[numer_index]
        denom = lst[denom_index]
        dec = round(numer/denom, 4)
    except IndexError:
        return ('Invalid index.')
    except ZeroDivisionError:
        return ('Cannot divide by zero.')
    except TypeError:
        return ('Incorrect type. Entries must be numbers.')
    return dec