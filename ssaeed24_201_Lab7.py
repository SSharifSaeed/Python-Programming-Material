'''
-------------------------------------------------------------------------------
Name: <Sharif Saeed>
Partner name: <first and last name of your partner> 
Assignment: Lab 7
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

#Part 1 -- Identify Mistakes

#Task 1
def total_cost(dictionary, cart):
    total = 0
    for item in cart: #iterating through cart in order to find the items 
        cost = dictionary[item]
        total += cost
    total = round(total, 2) #rounding total 2 decimal places
    return total




#Task 2

def most_expensive(dictionary):
    max_item = ''
    maxx = '' #initialize maxx
    for item in dictionary:
        max_item = item #set max item 
        if max_item > maxx: 
            maxx = max_item #set this to equal the max item of before 
            maxx_money = dictionary[item]
            #deleted max_item = item here and moved it before the if statement
    result = "The most expensive item in the store is " + maxx + " and costs $" + str(maxx_money) + "." #added maxx_money and dollar sign
    return result




# Part 2 -- write your own function with dictionaries 

#Task 3
def big_cities(city_dict, threshold):
    total = []
    for i in city_dict:
        if city_dict[i] >= threshold:
            total.append(i)
    return total



#Task 4

def vacation_destinations(places):
    vacation_dist = {}
    for i in places:
        place_name = i[0]
        i.pop(0)
        vacation_dist.update({place_name : i})
        
    return vacation_dist
