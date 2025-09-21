def pyramid(height):
    pyramid = ""
    for i in range(1, height + 1):
        row = ""
        for j in range(1, i + 1):
            if j % 2 == 1:
                row += "*"
            else:
                row += "-"
        row += "\n"
        pyramid += row

    return pyramid



def add_dicts(dict1, dict2):
    result = []
    for i in dict1:
        for j in dict2:
            if i == j:
                val = dict1[i] + dict2[j]
                result.append(val)
            
    return result



class EqualityTest:
    
    def __init__(self, some_lst, some_str):
        self.some_lst = some_lst
        self.some_str = some_str
    
    def equal_str(self, s):
        if self.some_str == s:
            return True
        else:
            return False
    
    def equal_lst(self, lst):
        if self.some_lst == lst:
            return True
        else:
            return False