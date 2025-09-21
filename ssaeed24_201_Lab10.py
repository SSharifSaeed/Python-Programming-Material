'''
-------------------------------------------------------------------------------
Name: <Sharif Saeed>
Partner name: Stephen Doudak 
Assignment: Lab 10
-------------------------------------------------------------------------------
Honor Code Statement: I received no assistance on this assignment that
violates the ethical guidelines set forth by the professor and class syllabus.
-------------------------------------------------------------------------------
Comments and Assumptions:
   -You may use all operators, tools, and other Python statements covered during the
    semester thus far
    -You may NOT import any modules (such as Math)
    -You may NOT use any other programming element that has not been covered in class
-------------------------------------------------------------------------------
'''
#Part 1 -- Working with Strings
def str_combo(string): #takes the first letter last letter and middle letters of a string then combines it
    if len(string) < 3:
        return string
    elif len(string) % 2 == 0: #this checks if the length is even
        first = string[0]
        last = string[-1]
        index = int((len(string) / 2))
        index2 = index - 1
        middle = string[index2] + string[index]
        if middle == '':
            total = first+last
        else:
            total = first+middle+last
    else:  #this is for odd length strings
        first = string[0]
        last = string[-1]
        index = len(string) // 2
        middle = string[index]
        if middle == '':
            total = first+last
        else:
            total = first+middle+last
    return total
    
   
#Part 2 -- Writing to a File and Reading From a File

def pythagorean_theorem(string): # This function checks a file then takes out the values of A and B to do the pythagorean theorem.
    file = open(f'{string}')
    file.readline()
    newfile = open('result.txt', 'w')
    for line in file:
        val = line.strip().split(',') #turns values into a list
        a = float(val[0]) #accesses the list and takes the first value
        b = float(val[1]) #accesses the list and takes the second value
        a = round(a, 2)
        b = round(b, 2)
        c = a**2 + b**2
        newfile.write('If a = ' + f'{float(str(round(a,2)))}' + ' and b = ' + f'{float(str(round(b,2)))}' + ', then c squared = ' + f'{float(str(round(c, 2)))}' + '.' + '\n')
    file.close()
    newfile.close()

