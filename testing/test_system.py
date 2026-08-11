def run_tests():
    print("="*40)
    print("    RUNNING AUTOMATED LAB TEST CASES")
    print("="*40)
    
    test_db = []

    # --- TEST CASE 1: CREATE ---
    print("\n[TEST 1 - CREATE]: Adding records to list database...")
    alice_record = {
        "id": "202401",
        "name": "Alice Smith",
        "skills": ["Python", "Git"],
        "section": ("CPE106L", "A")
    }
    bob_record = {
        "id": "202402",
        "name": "Bob Jones",
        "skills": ["Java"],
        "section": ("CPE106L", "B")
    }
    test_db.append(alice_record)
    test_db.append(bob_record)
    print("Added records for Alice Smith and Bob Jones.")

    # --- TEST CASE 2: READ ---
    print("\n[TEST 2 - READ]: Displaying current records:")
    for student in test_db:
        course_sec = f"{student['section'][0]}-{student['section'][1]}"
        skills_str = ", ".join(student["skills"])
        print(f" - ID: {student['id']} | Name: {student['name']} | Section: {course_sec} | Skills: [{skills_str}]")

    # --- TEST CASE 3: UPDATE ---
    print("\n[TEST 3 - UPDATE]: Adding skill 'Docker' to Student ID 202401...")
    target_id = "202401"
    for student in test_db:
        if student["id"] == target_id:
            student["skills"].append("Docker")
            print(f" Updated Skills for {student['name']}: {student['skills']}")

    print("\nAll 3 lab test cases executed successfully!")


if __name__ == "__main__":
    run_tests()