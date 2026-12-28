# Student Management System

A beginner-friendly command-line project for keeping student names, roll
numbers, and marks. It can add, display, search, update, and delete records.

## Run the program

1. Install Python 3 if it is not already installed.
2. Open a terminal in this project folder.
3. Run:

   ```text
   python student_management.py
   ```

   On some systems, use `python3 student_management.py` instead.
4. Choose an option from the menu and follow the prompts. Choose **6** to exit.

Marks must be a number from 0 to 100. Roll numbers are stored as text, so a
roll number such as `0012` keeps its leading zero. Records are held in memory:
they are cleared when the program exits.

## How the code works

1. **The records — `students = {}`**

   This is a dictionary. Each roll number is a key, and its value is another
   dictionary containing the student's name and marks. For example:

   ```python
   {"0012": {"name": "Asha", "marks": 88.5}}
   ```

   Using the roll number as the key makes it easy to find a student and prevents
   two records from having the same roll number.

2. **Reading marks — `get_marks()`**

   `input()` reads what the user types as text. `float()` converts that text to
   a number. The `try` and `except` statements handle text that is not numeric,
   while the loop asks again until the marks are between 0 and 100.

3. **Adding — `add_student()`**

   The function reads and checks the name and roll number, then asks for marks.
   It saves the details in `students` only if the required text is present and
   the roll number is not already in use.

4. **Displaying and searching**

   `display_students()` loops through every key and record in the dictionary.
   `search_student()` asks for one roll number and uses `students.get()` to
   look it up. Both functions give a useful message when a record is missing
   or the dictionary is empty.

5. **Updating — `update_student()`**

   The function first finds the record. You can enter a new name or marks; just
   press Enter to keep either existing value. Invalid marks are rejected and
   requested again.

6. **Deleting — `delete_student()`**

   After confirming that the roll number exists, `del` removes its record from
   the dictionary.

7. **The menu — `main()`**

   A `while` loop keeps showing the menu. The `if`/`elif` statements call the
   function that matches your choice. Choosing 6 uses `break` to leave the
   loop. The final `if __name__ == "__main__":` line starts the menu when you
   run this file directly.

## Project files

- `student_management.py` — the complete program.
- `README.md` — setup instructions and a step-by-step explanation.
