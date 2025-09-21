'''
-------------------------------------------------------------------------------
Name: <Sharif Saeed>
Partner name: <Stephen Doudaklian> 
Assignment: Lab 8
-------------------------------------------------------------------------------
Honor Code Statement: I received no assistance on this assignment that
violates the ethical guidelines set forth by the professor and class syllabus.
-------------------------------------------------------------------------------
Comments and Assumptions:
   -You may use all operators, tools, and other Python statemetns covered during the s
    semester thus far, up to and including lists
    -You may NOT import any modules (such as Math)
    -You may NOT use any other programming element that has not been covered in class
-------------------------------------------------------------------------------

'''

#Part 1 -- Returning a Value vs. Changing In-Place

#Partner A code
def len_to_area_in_place(list):
    for num in range(len(list)):
        number = list[num]
        rep = number * number
        list[num] = rep
        rep = 0
       
    return list

#Partner B code

def len_to_area_new_lst(length):
    area = []
    for i in length:
        i = i**2
        area.append(i)
    return area


#Part 2 -- Reflection

#write answers here

#The difference between partner A and parter B was that the code in partner A was swapping that values in the list that were already present therefore updating the current list.

# However for partner B code; They make a new list that would take values from the first one after being squared.

# in terms of memory they are different because the first one is updating the memory location while the second one is making a new memory location.

#Part 3 -- Using Default Arguments

#write code here

def plane_ticket_cost(basecst,destination,dom_int='domestic',tax=10):
    if dom_int == 'international':
        int_charge = 100
    else:
        int_charge = 0
    cost2 = basecst + int_charge    
    total_price = (cost2* (tax/100)) + cost2
    total_price = str(total_price)
    
    return 'A ticket to '+ destination +' costs $'+ total_price +'.'
    
    
    