# Field trip signups · Comprehensions A
# Work in order. Replace each None after its code-along.
# Run after every step. Its check should say True.

names = ["Maya", "Leo", "Sam"]

# STEP 1: Uppercase every name
# Make a badge-ready list in uppercase.
upper_names = [name.upper() for name in names]
print(upper_names)
print("Step 1 check:", upper_names == ["MAYA", "LEO", "SAM"])

# BOARD 1: Make a new list called clean with each city in lowercase.
# Method hint: text.lower() returns a lowercase copy: "HI".lower() gives "hi".
cities = ["BOSTON", "MIAMI", "AUSTIN"]
clean = [city.lower() for city in names]
print(clean)
print("Board 1 check:", clean == ['boston', 'miami', 'austin'])

# STEP 2: Find every name length
# Find how much room each name needs on a badge.
lengths = [len(name) for name in names]
print(lengths)
print("Step 2 check:", lengths == [4, 3, 3])

# BOARD 2: Make a list called counts: how many a’s in each pet name?
# Method hint: text.count("a") counts a’s: "banana".count("a") gives 3.
pets = ["cat", "turtle", "iguana"]
counts = [pet.count("a") for pet in pets]
print(counts)
print("Board 2 check:", counts == [1, 0, 2])

# STEP 3: Add a prefix to every name
# Make a label for everyone with the same prefix.
tags = ["Trip: " + name for name in names]
print(tags)
print("Step 3 check:", tags == ["Trip: Maya", "Trip: Leo", "Trip: Sam"])

# BOARD 3: Make a list called labels with Club added after each name.
# Method hint: text + " Club" adds a suffix: "Math" + " Club" gives "Math Club".
clubs = ["Robotics", "Art", "Chess"]
labels = [club + " Club" for club in clubs]
print(labels)
print("Board 3 check:", labels == ['Robotics Club', 'Art Club', 'Chess Club'])
