# Step 2: Resume Analyzer with Score

skills_required = ["python", "java", "sql", "communication", "teamwork", "problem solving"]

resume = input("Paste your resume text here:\n").lower()

found_skills = []
missing_skills = []

for skill in skills_required:
    if skill in resume:
        found_skills.append(skill)
    else:
        missing_skills.append(skill)

# Calculate score
score = (len(found_skills) / len(skills_required)) * 100

# Output
print("\n--- Analysis Result ---")
print("Skills Found:", found_skills)
print("Skills Missing:", missing_skills)
print("Resume Score:", int(score), "/100")

# Suggestions
print("\n--- Suggestions ---")
if score < 50:
    print("Your resume needs improvement. Add more relevant skills.")
elif score < 80:
    print("Good, but you can improve by adding more skills.")
else:
    print("Excellent resume!")

if "projects" not in resume:
    print("👉 Add projects to strengthen your resume")
if "internship" not in resume:
    print("👉 Add internship experience")