
def display_menu():
    print("\n" + "=" * 35)
    print(" STUDENT RECORD MANAGEMENT")
    print("=" * 35)
    print("1. Add a New Student (Create)")
    print("2. View All Students (Read/Display)")
    print("3. Add a Skill to Student (Update)")
    print("4. Exit")
    print("=" * 35)


def main():
    student_db = []
    while True:
        display_menu()
        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            student_id = input("Enter Student ID: ").strip()
            if any(student["id"] == student_id for student in student_db):
                print("\nError: Student ID already exists!")
                continue

            name = input("Enter Student Name: ").strip()
            skills_input = input("Enter skills (comma-separated): ")
            skills = [skill.strip() for skill in skills_input.split(",") if skill.strip()]
            course = input("Enter Course: ").strip()
            section = input("Enter Section: ").strip()
            student_db.append({
                "id": student_id,
                "name": name,
                "skills": skills,
                "section": (course, section),
            })
            print("\nStudent record added successfully!")

        elif choice == "2":
            if not student_db:
                print("\nNo student records found.")
            else:
                print("\nStudent Records:")
                for student in student_db:
                    course, section = student["section"]
                    skills = ", ".join(student["skills"])
                    print(
                        f"ID: {student['id']} | Name: {student['name']} | "
                        f"Section: {course}-{section} | Skills: [{skills}]"
                    )

        elif choice == "3":
            update_id = input("Enter Student ID to update skills: ").strip()
            for student in student_db:
                if student["id"] == update_id:
                    new_skill = input(f"Enter new skill for {student['name']}: ").strip()
                    if new_skill:
                        student["skills"].append(new_skill)
                        print(f"\nSuccess: Added '{new_skill}' to {student['name']}!")
                    break
            else:
                print("\nError: Student not found!")

        elif choice == "4":
            print("\nExiting the program. Goodbye!")
            break
        else:
            print("\nInvalid choice! Please enter a number between 1 and 4.")

if __name__== "__main__":
    main()# Test suite execution 
# Control operations logic 
