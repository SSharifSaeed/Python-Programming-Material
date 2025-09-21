'''
Honor Code Statement
Name: Sharif Saeed
Assignment: PA 4
Due Date: 10/23/23
Honor Code Statement: I received no assistance on this assignment that
violates the ethical guidelines set forth by professor and class syllabus.

Comments and Assumptions: A note to the grader as to any problems or
uncompleted aspects of the assignment, as well as any assumptions.
You can write in N/A if you don’t have any comments/assumptions.
N/A
NOTE:   width of source code should be <=80 characters to be readable on-screen.
12345678901234567890123456789012345678901234567890123456789012345678901234567890
'''

#This definition checks if total reactions is greater or equal to Threshold then the  individual is considered popular
def filter_popular(reacts_2D, names, threshold):
    index = 0
    popular = []
    for reacts in reacts_2D:
        reacts_total = 0
        for i in reacts: 
            reacts_total += i 
        if reacts_total >= threshold:
            popular.append(names[index])
        index += 1
    return popular 

#This function checks the total names and reactions then groups them according to their grouping order
def gather_engagement(names, reacts, grouping):
    groups = []
    finalgroup = []
    for name in names:
        groups.append(name)
        for i in grouping:
            for index in range(i):
                groups.append(reacts[index])  
            x = 0
            while x < i:
                reacts.pop(0)
                x += 1
            grouping.pop(0)
            finalgroup.append(groups)
            groups = []
            break
    return finalgroup



# This definition removes any zero values in a 2D list 
def clear_zeros(reacts_2D):
    list = []
    for i in reacts_2D:
        while 0 in i:
            i.remove(0)
        list.append(i)
        if i == []:
            list.remove(i)
    return list


#this code checks the values in the list and sees if there are any duplicates. then it combines the duplicates and puts it into a new list
def form_reactions_list(react_dict1, react_dict2):
    dict1 = react_dict1
    dict2 = react_dict2
    combined_dict = dict1.copy()
    for key, value in dict2.items():
        if key in combined_dict:
            combined_dict[key] += value
        else:
            combined_dict[key] = value

    final_list = [[key, value] for key, value in combined_dict.items()]
    
    return final_list

#this list turns the 2d list into a dictionary
def form_reactions_dict(reacts_2D):
    reactions_dict = {}
    total_reactions = 0
    for item in reacts_2D:
        key, value = item[0], item[1]
        reactions_dict[key] = value
        total_reactions += value
    reactions_dict['total'] = total_reactions
    return reactions_dict
    
