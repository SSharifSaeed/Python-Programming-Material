'''
Honor Code Statement
Name: Sharif Saeed
Assignment: PA 1
Due Date: Deadline Date here
Honor Code Statement: I received no assistance on this assignment that
violates the ethical guidelines set forth by professor and class syllabus.

Comments and Assumptions: A note to the grader as to any problems or
uncompleted aspects of the assignment, as well as any assumptions.
You can write in N/A if you don’t have any comments/assumptions.

NOTE:   width of source code should be <=80 characters to be readable on-screen.
12345678901234567890123456789012345678901234567890123456789012345678901234567890
'''

#function to convert cm to mm
def cm_to_mm(cm_val):
    mm = cm_val * 10
    return mm


#START

#write code here
#call the above function whenever you need to convert from centimeters to millimeters
#and store the returned result in a variable

print('One Calculator to Calculate Them All!')
 

#inputs for the sizes & print sequence
diameter_rng =float(input('\nDiameter of a ring (in cm)? '))
height_rng = float(input('Height of a ring (in mm)? '))

diametermm_rng = cm_to_mm(diameter_rng)

#calculate the volume of the ring without the inner portion cut out
volume_without = 3.14*((diametermm_rng/2)**2)*height_rng
print('Volume of a ring without the inner cutout is:',volume_without,'mm^3')

ratio_diameter = float(input('Ratio of the inner cutout diameter (as a decimal)?'))


#calculating the volume of the inner portion
volume_with = 3.14*(((diametermm_rng/2)*ratio_diameter)**2)*height_rng
volume_with_show = round(volume_with,2)
print(' Volume of the inner cutout is:',volume_with_show,'mm^3')

#Calculating the difference between the inner and outer
volume_total = volume_without-volume_with
volume_total_2 = round(volume_total,2)

print('Volume of a ring with the inner cutout is:',volume_total_2,'mm^3')

#Starting Section 2
print('\n***Rings of Power***')

num_of_rng = float(input('\nNumber of rings?'))
cost_of_material = float(input(' Cost of the material (in cents per cubic inch)?'))
forg_cost_rng = float(input(' Forging cost (in cents per ring)?'))



material_total = volume_total*num_of_rng
material_total = round(material_total,2)
print(' Total material needed is:',material_total,'mm^3')


#Starting to calculate the total number of cubes to purchase for the Rings of Power

amount_of_cubes = material_total/16387.064
amount_of_cubes = int(amount_of_cubes+1)-int(int(amount_of_cubes+1)-amount_of_cubes)
print('Total number of cubes to purchase is:',int(amount_of_cubes),'cube(s)')

#calculating the cost of ring of power 

cost_rop_total = (amount_of_cubes*cost_of_material)+(forg_cost_rng*num_of_rng)
rop_dollar = float(cost_rop_total/100)
rop_cents = float(cost_rop_total%100)
print('Cost for the Rings of Power is:',int(rop_dollar),'dollar(s) and',int(rop_cents),'cent(s)!') 

#starting section 3

print('\n***The One Ring***')

cost_of_material_2 = float(input('\nCost of the material (in cents per cubic inch)? '))
num_of_cubeperch = (volume_total/16387.064)
num_of_cubeperch = int(num_of_cubeperch+1)-int(int(num_of_cubeperch+1)-num_of_cubeperch)
print('Number of cubes to purchase is:',int(num_of_cubeperch),'cube(s)')
cost_2 = (num_of_cubeperch*cost_of_material_2)+(forg_cost_rng*3)
cost_2_dollar = float(cost_2/100)
cost_2_cents = float(cost_2%100)
print('Cost for the One Ring is:',int(cost_2_dollar),'dollar(s) and',int(cost_2_cents),'cent(s)!')

print('\nThis Shall Not Fail!')
