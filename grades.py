def calculate_average(score1, score2, score3):
   return(score1 + score2 + score3) / 3

def determine_grade(average):
    if average >= 70:
       return "A"
    elif average >= 60:
       return "B"    
    elif average >= 50:
       return "C"    
    elif average >= 45:
        return "D"    
    else:
        return "F"    

def pass_or_fail(average):
    if average >= 45:
        return "Pass"        
    else:
        return "Fail"    