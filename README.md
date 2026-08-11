
# Lab Activity 2: Student Record Management System

A simple Python program for managing student records using an in-memory database. Developed for **CPE106L - Software Design Laboratory**.

## Features
* **Create:** Adds new students while checking for duplicate IDs.
* **Read:** Formats and displays all current student records.
* **Update:** Appends new skills to an existing student's record.
* **Exit:** Exits the program.

## Data Structures Used
* **List:** Used as the main database container (`student_db = []`) and for storing skills lists.
* **Dictionary:** Represents each individual student's record.
* **Tuple:** Stores immutable course and section information `(Course, Section)`.
* **String:** Handles text inputs like student names and IDs.

## How to Run

1. **Run the main application:**
   ```bash
   python student_system.py
