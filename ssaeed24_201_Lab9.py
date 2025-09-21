'''
-------------------------------------------------------------------------------
Name: <Sharif Saeeed>
Partner name: <first and last name of your partner>
Assignment: Lab 9
-------------------------------------------------------------------------------
Honor Code Statement: I received no assistance on this assignment that
violates the ethical guidelines set forth by the professor and class syllabus.
-------------------------------------------------------------------------------
'''
#Task 1 -- Complete the Program
'''
1) Data type(s) of parameter(s): 
a list of names
2) Data type(s) or return value:
returning the function using the list you just edited by either removing the value or splicing 
3a) Base case control (on parameters):
return names 
3b) Base case value (match return type):
initial list 
4a) Recursive call('progress towards the base case'):
calling the list sliced by after the first index
4b) Use of recursive result: 
all the values stored were returned after the list was empty.
'''
def no_lola(names):
    
    if len(names) == 0: # base case
        return names
    elif names[0] == 'Lola':
        names.remove('Lola')
        return no_lola(names)
    else:
        return [names[0]] + no_lola(names[1:])


#Task 2 -- Write the Program
'''
1) Data type(s) of parameter(s): 
string of random code parameters were the string of code and default parens=0
2) Data type(s) or return value:
return values are spliced after the first value in order to check the next value in the string
3a) Base case control (on parameters):
base case is to see the length of the original string in order to check whether there are open parenthesis or not
3b) Base case value (match return type):
bool of true or false based off the value of the open_parens variable.
4a) Recursive call('progress towards the base case'):
i turned the open_parens into an iteration variable in a sense as i saw a ( or ) 
4b) Use of recursive result: 
after counting all the parenthesis i checked my iterative varible.
'''

def has_balanced_parens(the_string, open_parens=0):
    if len(the_string) == 0:
        if open_parens > 0:
            return False
        else:
            return True
    if the_string[0] == '(':
        open_parens +=1
        return has_balanced_parens(the_string[1:],open_parens)
    if the_string[0] == ')':
        open_parens -=1
        return has_balanced_parens(the_string[1:],open_parens)
    else:
        return has_balanced_parens(the_string[1:],open_parens)
