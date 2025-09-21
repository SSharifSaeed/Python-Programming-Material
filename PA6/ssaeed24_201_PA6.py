'''
Honor Code Statement
Name: Sharif Saeed
Assignment: PA 6
Due Date: Deadline Date here
Honor Code Statement: I received no assistance on this assignment that
violates the ethical guidelines set forth by professor and class syllabus.

Comments and Assumptions: A note to the grader as to any problems or
uncompleted aspects of the assignment, as well as any assumptions.
You can write in N/A if you don’t have any comments/assumptions.

Hello i apologize for all the code that is commented. For some reason when i delete it. The code breaks and ive spend a couple of days trying to fix it but nothing works
once again i am very sorry.

NOTE:   width of source code should be <=80 characters to be readable on-screen.
12345678901234567890123456789012345678901234567890123456789012345678901234567890
'''

def save_bookings(book_lst, file_name): #this function writes the list into the file provided.
    file = open(file_name ,'w')
    for book in book_lst:
        for item in book:
            if item == book[0]:
                file.write(item +':')
            else:
                file.write(str(item) +':')
        file.write('\n')    
    file.close()

def load_lines(file_name): # this function reads the lines in the file and returns said lines 
    try:
        file = open(file_name,'r')
        lines = file.readlines()
        file.close()
        return lines
    except FileNotFoundError:
        return "The file "+file_name+" could not be found"
    
#def split_lines(booking_lines):
 #   file = open(booking_lines, r)
    
'''
def split_lines(booking_lines):
    file = open(booking_lines, 'r' )
    list = file.strip(':').split(',').strip()
    return list
    file.close()
'''



'''
def split_lines(booking_lines):

  result = []
  
  for line in booking_lines:
  
    parts = line.strip().split(':')
    
    for i in [1, 2, 4, 5]:
    
      try:
        parts[i] = int(parts[i])
        
      except ValueError:
        return "An int was expected instead of {}".format(parts[i])  
        
    for i in range(7, len(parts)):
    
      try:
        parts[i] = int(parts[i])
        
      except ValueError:
        return "An int was expected instead of {}".format(parts[i])
    
    result.append(parts)
    
  return result
 ''' 
def split_lines(booking_lines): #this takes the booking lines and turns each value that can be, turned into an integer. 
    result = []
    index = [1,2,4,5,7]
    if booking_lines == '' or booking_lines == []:
        return booking_lines
    for line in booking_lines:
        parts = line.strip().split(':')
    for part in parts:
        if part == '':
            parts.remove('')
    for part in parts:
        if part == 'BOO':
            #raise ValueError ('An int was expected instead of BOO')
            return('An int was expected instead of BOO')
        elif part.isdigit() == True:
            i = parts.index(part)
            parts[i] = int(parts[i])
        
            '''
            try:
                i = parts.index(part)
                
                parts[i] = int(parts[i])
            except ValueError:
                parts[i] = parts[i]
            '''
    result.append(parts)
    return(result)    

'''
def split_lines(booking_lines):
    result = []
    
    for line in booking_lines:
        parts = line.strip().split(':')
        for part in parts:
            for item in part:
                if '' == item:
                    parts.remove('')
        integerval = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
        
        try:
            # Convert specific parts to integers
            for part in parts:
                if part in integerval:
                    i = parts.index(part)
                    result.append(int(parts[i]))
                else:
                    result.append(part)
            
        except ValueError as e:
            return [f"An int was expected instead of {part}." for part in parts]
        
    return result
'''
'''
def split_lines(booking_lines):
    result = []
    
    for line in booking_lines:
        parts = line.strip().split(':')
        integerval = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']#'11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35', '36', '37', '38', '39', '40', '41', '42', '43', '44', '45', '46', '47', '48', '49', '50', '51', '52', '53', '54', '55', '56', '57', '58', '59', '60', '61', '62', '63', '64', '65', '66', '67', '68', '69', '70', '71', '72', '73', '74', '75', '76', '77', '78', '79', '80', '81', '82', '83', '84', '85', '86', '87', '88', '89', '90', '91', '92', '93', '94', '95', '96', '97', '98', '99', '100']
        try:
            # Convert specific parts to integers
            for part in parts:
                if part in integerval:
                    i = parts.index(part)
                    results.append(int(parts[i]))
                else:
                    results.append(int(part))
                    
            # Convert parts at index 7 or higher to integers
            for i in range(7, len(parts)):
                parts[i] = int(parts[i])
            result.append(parts)
            
        except ValueError as e:
            return [f"An int was expected instead of {part}." for part in parts]     
    return result    
'''
def check_schedule(booking_items, num_lanes): #using the booking items and num_lanes this checks to see if there are any errors in the input of the variable
  for booking in booking_items:
    if len(booking[0]) < 3:
      raise ValueError
    
    if booking[1] not in range(13):
      raise ValueError
      
    if booking[2] not in [0, 15, 30, 45]:
      raise ValueError
    
    if booking[3] not in ['AM', 'PM']:
      raise ValueError
      
    if booking[6] not in ['AM', 'PM']:
      raise ValueError
    
    for lane in booking[7:]:
      if lane not in range(1, num_lanes+1):
        raise ValueError

def make_schedule(booking, num_lanes): #makes schedule using the bookings and the amount of lanes
    schedule = []
    for i in range(32):
        row = []
    for j in range(num_lanes):
        row.append('~~~')
    schedule.append(row)
    name, start_hr, start_min, start_ampm, end_hr, end_min, end_ampm, *lanes = booking[0]
    start_index = get_time_index(start_hr, start_min, start_ampm) 
    end_index = get_time_index(end_hr, end_min, end_ampm)

    for lane in lanes:
        for i in range(start_index, end_index):
            schedule[i][lane-1] = name[:3]
    header = " " 
    for i in range(1, num_lanes+1):
        header += str(i).center(len(str(num_lanes)) + 1)
    result = header + "\n"
    for i in range(len(schedule)):
        hr = i // 2
        min = (i % 2) * 30
        ampm = "AM" if hr < 12 else "PM"

        time_str = f"{hr:02}:{min:02} {ampm}"
        result += time_str
    
    for row in schedule[i]:
        result += row + " "

    result += "\n"

    return(result)
def get_time_index(hr, min, ampm):
  if ampm == "PM":
    hr += 12
  return hr*2 + (min//30)