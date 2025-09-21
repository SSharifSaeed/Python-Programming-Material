def save_bookings(book_lst, file_name):
    file = open(file_name ,'w')
    for book in book_lst:
        for item in book:
            if item == book[0]:
                file.write(item +':')
            else:
                file.write(str(item) +':')
        file.write('\n')    
    file.close()
	
	
	
def load_lines(file_name):
    try:
        file = open(file_name,'r')
        lines = file.readlines()
        file.close()
        return lines
    except FileNotFoundError:
        return "The file "+file_name+" could not be found"
		
		
		
def split_lines(booking_lines):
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
	result.append(parts)
    return(result) 
	
	

def check_schedule(booking_items, num_lanes):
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



def make_schedule(booking, num_lanes):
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
	
	