# CHALLENGE
# You have access to a database of student_scores in the format of a dictionary. The keys in student_scores are the names of the students and the values are their exam scores. 
# Write a program that converts their scores to grades.
# By the end of your program, you should have a new dictionary called student_grades that should contain student names as keys and their assessed grades for values. 



# Student Score Database (Key=Names, Value=Exam Scores)
student_scores = {
    "Senodh":93,
    "Miyuru":66,
    "Nethula":77,
    "Daham":17,
    "Siluna":39
    }

# Creates an Empty Dictionary to be used for Score to Grade Conversion
student_grades = {}

# Using a for loop to go through all the key:value pairs in the dictionary 'student_scores' using a temporary placeholder 'student'
for student in student_scores:
    # Using a variable 'score' to store each exam score ie 'value' in key:value pair of 'student_scores' 
    score = student_scores[student] 
    # The variable 'score' is used below in the if/else/elif statement to convert Scores to Grades according to Exam Score
    if score >= 91:
        student_grades[student] = "Outstanding"
    elif score >= 81:
        student_grades[student] = "Exceeds Expectations"
    elif score >= 71:
        student_grades[student] = "Acceptable"
    else:
        student_grades[student] = "Fail"

# Printing the Grades ie Scores converted by the if/else/elif statements above       
print(student_grades)






