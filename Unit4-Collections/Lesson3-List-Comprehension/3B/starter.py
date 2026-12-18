# Field trip signups · Comprehensions B
# Use this file for all three VS Code code-alongs.
# Read the task slide, replace one None, and run its check.
# Compare with the reveal after you have tried it.

names = ["Maya", "Leo", "Sam"]
grades = [9, 10, 11, 10]
confirmed = ["Maya", "Sam"]

# STEP 1: Keep grades 10 and up
# Only grades 10 and up can sign up.
eligible = [g for g in grades if g >= 10]
print(eligible)
print("Step 1 check:", eligible == [10, 11, 10])

# STEP 2: Make labels for eligible grades
# Keep eligible grades and turn them into labels.
grade_tags = [f"Grade {grade}" for grade in grades if grade >= 10]
print(grade_tags)
print("Step 2 check:", grade_tags == ["Grade 10", "Grade 11", "Grade 10"])

# STEP 3: Label every signup
# Give every signup a status, even when they’re still waiting.
status = [f"{name} is {'Confirmed' if name in confirmed else 'Waitlisted'}" for name in names]
print(status)
print("Step 3 check:", status == ["Confirmed", "Waitlisted", "Confirmed"])
