'''
-------------------------------------------------------------------------------
Name: <Sharif Saeed>
Partner name: <> 
Assignment: Lab 6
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
#Part 1 -- Complete the function in given in the lab task instructions

def all_names(firsts, lasts):
    full_names = []
    for f_name in firsts: #over the firstnames
        for l_name in lasts: #over the lastnames
            full_names.append(f_name + ' ' + l_name) #make name
    return full_names






#Part 2 -- Write the function given in the lab task instructions

def count_names(all_names, common_names):
    number = 0
    for names in all_names:
        for t_names in common_names:
            if names == t_names:
                number += 1
    return number 



