#1
def create_bottom(dim, val):
	col = 1
	lst = []
	for i in range(dim):
		lst2 = []
		for j in range(col):
			lst2.append(val)
		lst.append(lst2)
		col+=1
	return lst
	

#print(create_bottom(5, 0))


#2
def sum_even(xs):
	sum = 0
	for i in range(1, len(xs)):
		for j in range(1, len(xs[i])):
			if xs[i][j] % 2 == 0:
				sum+=xs[i][j]
	
	return sum
	

#print(sum_even([[1,2,3], [4, 5, 6], [7,8,9]]))
	

#3
def pos_summation(xs):
	sum = 0
	for i in range(len(xs)-1):
		for j in range(len(xs[i])-1):
			if xs[i][j] >= 0 and xs[i][j] < 10:
				sum+=xs[i][j]	

	return sum
	

#print(pos_summation([[1, 12, 3], [4, 5, 6], [7, 8, 9]]))


#4
def total_neg(xs):
	sum = 0
	for i in range(len(xs)-1):
		for j in range(1, len(xs[i])):
			if xs[i][j] < 0 and xs[i][j] > -100:
				sum+=xs[i][j]
	return sum
	

#print(total_neg([[1, -200, -3], [4, -5, -6], [-7, -8, 9]]))


#5
def check_flour(customers, flour_amt):
	
	total_amt = customers * 6 #total flour needed for all customers
	extra_loaf = 0
	
	if customers >= 50:
		extraCust = customers - 50
		amt = int(extraCust/10)
		extra_loaf = (amt * 3)*3 #calculating flour needed for extra loaves
	
	if flour_amt > total_amt+extra_loaf:
		result = "bake the max"
	elif flour_amt == total_amt:
		result = "bake the min"
	else:
		result = "not enough"
	return result
	
'''	
print(check_flour(5, 25))
print(check_flour(10, 200))
print(check_flour(75, 450))
print(check_flour(60, 400))
'''

#6
def remove_evens(xs):
	mydict = {}
	
	for i in range(len(xs)):
		if xs[i] not in mydict:
			mydict[xs[i]] = 1
		else:
			mydict[xs[i]] += 1
	
	for i in range(len(xs)):
		j = 0
		while j < len(xs):
			if mydict[xs[j]]%2 == 0:
				del xs[j]
			j+=1

'''	 
lst1 = [1, 2, 3, 1, 3, 6, 8, 2, 3]
remove_evens(lst1)
print(lst1)

lst2 = [4, 5, 5, 2, 7, 2, 6, 7, 7]
remove_evens(lst2)
print(lst2)

lst3 = [4, 4, 4, 4, 1, 2, 2, 100, 100]
remove_evens(lst3)
print(lst3)
'''


#7
def average_grade(grades, student):
	if student not in grades:
		return False
	else:
		count = 0
		total = 0
		for v in grades[student].values():
			total += v
			count += 1
		average = total/count
		return round(average, 2)
		
'''		
grades = {"Alex" : {"CS112":3.8, "Math113":3.6, "Hist100":4},
 "Mike" : {"COM100":3, "ENG210":3.9, "CS110":4, "ECE310":2.6},
 "Mary" : {"COM100":3, "Math113":4},
 "Liz"  : {"CS112":3.4, "Hist100":2.3, "ECE310":4, "CS110":3.5, "COM100":3.7}}
 
print(average_grade(grades, "Liz"))
'''

#8
def missing_chars(filename, chars):
	file = open(filename)
	words = file.read()
	file.close()
	words = words.strip("\n")
	i = 0
	count = len(words)

	for i in range(len(words)):
		if words[i].lower() in chars:
			count = count-1
		elif words[i] == " ":
			count = count-1
	return count

			
		
#print(missing_chars("inputfile.txt", "hello")) 


#9
def pattern2file(filename, dim, char1, char2):
	writefile = open(filename, 'w')
	
	size = 1
	for i in range(1, dim):
		size = size*2
	
	start = 1
	for line in range(dim):
		pattern = ""
		for i in range(start):
			pattern += char1
		for j in range(size-start):
			pattern += char2
		start = start * 2
		
		writefile.write(pattern + "\n")
	
	writefile.close()
	
#pattern2file("output.txt", 4, 'A', 'B')


#10
def counter(xs):
	if len(xs) == 0:
		return 0
	elif len(xs) == 1:
		if xs[0] == 0:
			return 1
		else:
			return 0
	else:
		if xs[0] == 0:
			return 1 + counter(xs[1:])
		else:
			return counter(xs[1:])

#print(counter([-3, 0, 1, -5, 2, 3, -2, -1, 4, 5, 0, -4]))
#print(counter([0, 0, 0, -5, 0, 0, -2, 0, 4, 5, 0, 0]))


#11
class car():
	def __init__(self, make, model, year):
		self.make = make
		self.model = model
		self.year = year
	def __str__(self):
		return f'Make: {self.make}, Model: {self.model}, Year: {self.year}'
	def __eq__(self, other):
		if (self.make == other.make and self.model == other.model and self.year == other.year):
			return True
		else:
			return False
		
'''
c1 = car("Jeep", "Wrangler", 2020)
c2 = car("Toyota", "Camry", 2017)
c3 = car("Jeep", "Wrangler", 2020)

print(c1,"\n",c2,"\n",c3)
if(c1 == c3):
	print(True)
else:
	print(False)
'''


#12
def sum_list(filename):
	try:
		myfile = open(filename)
		lst = myfile.read()
		lst = lst.split("\n")
		
		total = 0
		for num in lst:
			total += int(num)
			
		return total
	except FileNotFoundError:
		return "File Not Found"
	except ValueError as e:
		return "Value Error: " + str(e)
	except Exception as e:
		return "Error: " + str(e)

#print(sum_list("inputfile2.txt"))
	
	
#ENDS HERE -------------------------------------------------------------------------------------------------------------------	



'''
Write a function called find_word_values_list() that takes in a list of strings and a dictionary of
point values for various characters. Return a parallel list to the list of strings for the point value
of each word.
Example:
print(find_word_values_list(["cucumber", "telephone", "potato", "giraffe"], {"a":1, "b":2, "e":0,"o":9, "p":11})) 
      â†’ [2, 20, 30, 1]
'''
def find_word_values_list(lst, dict):
    result = []
    for i in range(len(lst)):
        []
        result.append(0)
        for j in lst[i]:
            if j in dict:
                []
                result[i] += dict[j]
    return result
    


# Testing find_word_values_list
print(find_word_values_list(["cucumber", "telephone", "potato", "giraffe"], {"a":1, "b":2, "e":0,"o":9, "p":11})) 
# â†’ [2, 20, 30, 1]



'''
2) Write a function that is called gravitate() that takes a 2D list of integers, and a string direction.
Gravitate the sum of the sublists to the direction.
Examples:
print(gravitate([[1, 2, 3], [4, 5, 6]], â€œleftâ€)) â†’ [[6, 0, 0], [15, 0, 0]]
print(gravitate([[1, 2, 3], [4, 5, 6]], â€œrightâ€)) â†’ [[0, 0, 6], [0, 0, 15]]
'''
def gravitate(nums, direction):
    for i in range(len(nums)):
        summy = 0
        for j in range(len(nums[i])):
            summy += nums[i][j]
            nums[i][j] = 0
        if direction == 'left':
            nums[i][0] = summy
        else:
            nums[i][-1] = summy

    return nums



# Testing gravitate
print(gravitate([[1, 2, 3], [4, 5, 6]], "left"))     #â†’ [[6, 0, 0], [15, 0, 0]]
print(gravitate([[1, 2, 3], [4, 5, 6]], "right"))    #â†’ [[0, 0, 6], [0, 0, 15]]



'''
Write a function that counts the frequency of each character in a string as a key value pair in
a dictionary.
Examples:
print(frequency(â€œgoogle.comâ€)) â†’ {â€œgâ€:2, â€œoâ€:3, â€œlâ€:1, â€œeâ€:1, â€œ.â€:1, â€œcâ€:1, â€œmâ€:1}
'''
def frequency(word):
    result = {}
    for i in word:
        if i not in result:
            result[i] = 1
        else:
            result[i] += 1

    return result

# Testing frequency
print(frequency("google.com"))   #â†’ {â€œgâ€:2, â€œoâ€:3, â€œlâ€:1, â€œeâ€:1, â€œ.â€:1, â€œcâ€:1, â€œmâ€:1}



'''
Write a function that is called fileIO() that takes in a file. Your goal is to write to a new file that
is formatted as follows:
input file:

Fun Math Questions!!!
What's the result of 3 multiplied by 4 plus 2 ?
What's the result of 12 divided by 2 minus 3 ?
What's the result of 10 multiplied by 5 minus 6 ?
What's the result of 15 divided by 3 plus 4 ?

output file:

Result: 14
Result: 3
Result: 44
Result: 9
'''
def fileIO(f_name):
    input_file = open(f_name, "r")
    output_file = open("result.txt", "w")
    input_file.readline() 
    input_lst = input_file.readlines()
    for i in input_lst:
        i = i.split()
        num1 = int(i[4])
        num2 = int(i[7])
        num3 = int(i[9])

        #step 1
        if i[5] == "multiplied":
            num1 *= num2
        else:
            num1 /= num2

        #step 2
        if i[8] == 'plus':
            num1 += num3
        else:
            num1 -= num3

        output_file.write("Result: " + str(int(num1)) + "\n")

    input_file.close()
    output_file.close()

    
# Testing fileIO
fileIO("fileInput.txt")

# Copy and paste the below text into a file named fileInput.txt and place that 
#file in the same directory as this one.
'''
Fun Math Questions!!!
What's the result of 3 multiplied by 4 plus 2 ?
What's the result of 12 divided by 2 minus 3 ?
What's the result of 10 multiplied by 5 minus 6 ?
What's the result of 15 divided by 3 plus 4 ?
'''
	
	
	
	
	
	
