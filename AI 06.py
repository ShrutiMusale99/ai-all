# Expert System for Employee Performance Evaluation

def evaluate_employee(experience, projects, attendance, rating):
    
    score = 0

    # Rule 1: Experience
    if experience >= 5:
        score += 3
    elif experience >= 2:
        score += 2
    else:
        score += 1

    # Rule 2: Projects completed
    if projects >= 10:
        score += 3
    elif projects >= 5:
        score += 2
    else:
        score += 1

    # Rule 3: Attendance percentage
    if attendance >= 90:
        score += 3
    elif attendance >= 75:
        score += 2
    else:
        score += 1

    # Rule 4: Performance rating
    if rating >= 4.5:
        score += 3
    elif rating >= 3.0:
        score += 2
    else:
        score += 1

    # Final Evaluation
    if score >= 11:
        return "Excellent Performance"
    elif score >= 8:
        return "Good Performance"
    elif score >= 5:
        return "Average Performance"
    else:
        return "Poor Performance"

# Driver code
experience = int(input("Enter years of experience: "))
projects = int(input("Enter number of completed projects: "))
attendance = float(input("Enter attendance percentage: "))
rating = float(input("Enter performance rating (out of 5): "))

result = evaluate_employee(experience, projects, attendance, rating)

print("\nEmployee Evaluation Result:", result)