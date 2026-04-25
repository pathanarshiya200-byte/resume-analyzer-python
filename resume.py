# Resume Analyzer - Advanced Version

import os

# Skills database
skills_required = [
    "python", "java", "sql", "communication",
    "teamwork", "problem solving", "projects", "internship"
]

def get_resume():
    print("\n1. Paste resume")
    print("2. Load from file")

    choice = input("Choose option (1/2): ")

    if choice == "1":
        return input("\nPaste your resume text:\n").lower()

    elif choice == "2":
        file_name = input("Enter file name (example: resume.txt): ")

        if not os.path.exists(file_name):
            print("❌ File not found.")
            return None

        with open(file_name, "r") as file:
            return file.read().lower()

    else:
        print("❌ Invalid choice.")
        return None


def analyze_resume(resume):
    found = []
    missing = []

    for skill in skills_required:
        if skill in resume:
            found.append(skill)
        else:
            missing.append(skill)

    score = (len(found) / len(skills_required)) * 100
    return found, missing, int(score)


def show_results(found, missing, score):
    print("\n========== RESUME ANALYSIS ==========")

    print("\n✅ Skills Found:")
    for skill in found:
        print(f" - {skill}")

    print("\n❌ Skills Missing:")
    for skill in missing:
        print(f" - {skill}")

    print(f"\n📊 Resume Score: {score}/100")

    print("\n💡 Suggestions:")
    if score < 50:
        print("🔴 Your resume needs significant improvement.")
    elif score < 80:
        print("🟡 Good, but can be improved.")
    else:
        print("🟢 Excellent resume!")

    if "projects" not in found:
        print("👉 Add projects to showcase your skills.")
    if "internship" not in found:
        print("👉 Include internship experience.")


def main():
    resume = get_resume()

    if resume:
        found, missing, score = analyze_resume(resume)
        show_results(found, missing, score)


if __name__ == "__main__":
    main()