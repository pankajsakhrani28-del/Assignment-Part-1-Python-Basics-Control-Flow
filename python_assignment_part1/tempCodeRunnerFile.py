# Task 4 — String Manipulation Utility

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# 1. Strip whitespace
clean_essay = essay.strip()
print("1. Clean Essay:")
print(clean_essay)

# 2. Convert to Title Case
title_case = clean_essay.title()
print("\n2. Title Case:")
print(title_case)

# 3. Count occurrences of "python"
count_python = clean_essay.count("python")
print("\n3. Count of 'python':", count_python)

# 4. Replace "python" with "Python 🐍"
replaced = clean_essay.replace("python", "Python 🐍")
print("\n4. Replaced Text:")
print(replaced)

# 5. Split into sentences
sentences = clean_essay.split(". ")
print("\n5. Sentences List:")
print(sentences)

# 6. Print numbered sentences
print("\n6. Numbered Sentences:")
for i, sentence in enumerate(sentences, start=1):
    sentence = sentence.strip()
    
    # Ensure sentence ends with a period
    if not sentence.endswith("."):
        sentence += "."
    
    print(f"{i}. {sentence}")