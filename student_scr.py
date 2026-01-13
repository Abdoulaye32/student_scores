def grades(average):
    "Determines the letter grade based on the average scores"
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'

students = []
numStudent = int(input("How many student's scores do you want to capture?\n"))

# Predefine the 5 subjects
subject_names = ["Math", "English", "Science", "History", "Geography"]

for i in range(1, numStudent + 1):
    print(f"\nData for Student #{i}:")
    name = input("Enter student name: ")
    students.append(name)
    
    current_student_scores = []
    for sub in subject_names:
        score = float(input(f"Enter score for {sub}: "))
        current_student_scores.append(score)
    
    # Calculate average for this specific student
    avg = sum(current_student_scores) / len(subject_names)
    
    # Display the result for this student
    print(f"Name: {name}")
    print(f"Average: {avg:.2f}")
    print(f"Grade: {grades(avg)}")

print("\n--- Process Complete ---")




    

    

