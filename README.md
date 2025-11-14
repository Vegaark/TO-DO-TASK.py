**THE INTERVIEW QUESTIONS OF 14.11.2025**

1. How do you open and write to a file in Python?
   
 ANS: with open("file.txt", "w") as f:
      f.write("Hello World")

2. What are common file modes?

ANS:
"r" → Read mode
"w" → Write mode (overwrites file)
"a" → Append mode
"r+" → Read and write mode

3. What is the use of .strip()?

ANS:
*removes extra spaces
*Newline character \n
*Leading and trailing whitespace

4. How do lists work in Python?
ANS:
A list is a data structure in Python used to store multiple items in order.

5. What is the difference between append() and insert()?
ANS:
*append(x) → adds an item at the end of the list
*insert(i, x) → adds an item at a specific position in the list

6. How can you remove elements from a list?
ANS:
You can remove elements using:

*pop(index) – removes item at a given position
*remove(value) – removes the first matching value
*del list[index] – deletes an item using its index

7. What are context managers (with statement)?
ANS:
Context managers handle opening and closing of resources automatically.

8. How do you loop through a file line by line?
ANS:
with open("data.txt", "r") as f:
    for line in f:
        print(line.strip())
   
9. What is a data structure?
ANS:
A data structure is a method of storing and organizing data so it can be used efficiently.

10. What happens if the file doesn't exist?
ANS:
If you try to open a non-existing file in read mode "r", Python gives a:
FileNotFoundError
_____________________________________________________________________________________________________________________________________________________________________________________________________________________
_____________________________________________________________________________________________________________________________________________________________________________________________________________________
**THE INTERVIEW QUESTIONS OF 13.11.2025**

1. What is normalization?

ANS:
Normalization is the process of arranging data in a database to reduce redundancy (duplicate data) and improve data integrity.
It breaks large tables into smaller related tables to make data clean, efficient, and error-free.

2. Explain primary key vs. foreign key.
ANS:

*Primary Key: A unique identifier for each record in a table. It cannot be NULL.
Example: student_id in a Students table.
*Foreign Key: A field in one table that refers to the primary key of another table.
It is used to create a relationship between two tables.

3. What are constraints?
ANS:
Constraints are rules applied to database columns to control what type of data can be stored.
They ensure accuracy and reliability.

Examples:

*NOT NULL – value cannot be empty
*UNIQUE – no duplicate values
*PRIMARY KEY – unique + not null
*FOREIGN KEY – links tables
*CHECK – enforces a condition
*DEFAULT – sets a default value

4. What is a surrogate key?
ANS:
A surrogate key is an artificial or system-generated unique key used to identify a record.
It has no real-world meaning.

5. How do you avoid data redundancy?
ANS:
Redundancy can be avoided by:
*Applying normalization
*Using proper table design
*Using primary and foreign keys
*Avoiding duplicate data entry
*Splitting data into smaller related tables

6. What is an ER diagram?

An ER (Entity–Relationship) diagram is a visual representation of a database structure.
It shows:
Entities (tables)
Attributes (columns)
Relationships (links between tables) It is used for database planning and design.

7. What are the types of relationships in DBMS?
ANS:
There are three main types:

*One-to-One 
One record in Table A relates to one record in Table B.
*One-to-Man
One record in Table A relates to many records in Table B.
*Many-to-Many 
Many records in Table A relate to many records in Table B


8. Explain the purpose of AUTO_INCREMENT.
ANS:
AUTO_INCREMENT automatically increases the value of a numeric column whenever a new row is inserted.
Used mostly for primary keys so each record gets a unique ID.


9. What is the default storage engine in MySQL?
ANS:
The default storage engine in MySQL is InnoDB.
It supports:

Transactions
Foreign keys
Row-level locking
High reliability

10. What is a composite key?
ANS:
A composite key is a combination of two or more columns that together uniquely identify a record in a table.
Used when a single column cannot uniquely identify the record.
Example:
(student_id, course_id) together make a unique key in an enrollment table.
