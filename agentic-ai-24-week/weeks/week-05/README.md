# Week 05 - Python Database Integration

**Official week title:** Python Database Integration (from the Week 5 materials)  
**Status:** Materials added; review in progress  
**Date / schedule:** Week 5 of 24

## Overview

Week 5 extends the Week 4 file-handling work into structured data storage. You will compare files and databases, learn how tables and keys work, write SQL against SQLite, connect Python to a database with `sqlite3`, and build a persistent product catalog application for eComMART.

## Learning objectives

Derived from the Week 5 lessons and practice tasks:

- Explain why an application may use a database instead of only JSON or CSV files.
- Understand tables, rows, columns, data types, primary keys, and common key types.
- Create and initialize a SQLite database from Python.
- Write SQL to create tables, insert records, query and filter data, update values, and delete records.
- Connect Python to SQLite and work with connections, cursors, parameters, and fetched results.
- Use parameterized queries instead of building SQL with string concatenation.
- Commit successful changes and understand when rollback is needed.
- Organize database operations into reusable Python functions.
- Handle common errors and verify that data persists between application runs.

## Start here

- [Week 5 course guide](<Week 5/README.md>) - the full learning path, conventions, and prerequisites.
- [Files vs Databases](<Week 5/01_Database_Fundamentals/01_Files_vs_Databases.md>) - the first lesson.
- [Examples guide](<Week 5/Examples/00_START_HERE.md>) - runnable examples and setup instructions.

## Course contents

| Section | Focus | Lessons or files |
|---|---|---|
| [01 - Database Fundamentals](<Week 5/01_Database_Fundamentals>) | Files versus databases, tables, records, and primary keys | 2 lessons |
| [02 - SQLite and SQL](<Week 5/02_SQLite_and_SQL>) | Creating the database, inserting, querying, updating, and deleting products | 4 lessons |
| [03 - Python and SQLite](<Week 5/03_Python_and_SQLite>) | Connections, cursors, results, parameterized queries, and transactions | 3 lessons |
| [04 - Building the eComMART Catalog](<Week 5/04_Building_the_eComMART_Catalog>) | Database design, CRUD operations, persistence, and agent preparation | 4 lessons |
| [05 - Practice and Review](<Week 5/05_Practice_and_Review>) | Guided SQL practice, guided Python practice, and the independent challenge | 4 files including solutions |
| [Examples](<Week 5/Examples>) | Setup script, SQL examples, Python examples, and the database file | 8 files |

## Practice and review

| Task | Link |
|---|---|
| Guided SQL practice | [Open lesson](<Week 5/05_Practice_and_Review/01_Guided_SQL_Practice.md>) |
| Guided Python database practice | [Open lesson](<Week 5/05_Practice_and_Review/02_Guided_Python_Database_Practice.md>) |
| Independent product catalog challenge | [Open challenge](<Week 5/05_Practice_and_Review/03_Independent_Product_Catalog_Challenge.md>) |
| Practice solutions | [Open solutions](<Week 5/05_Practice_and_Review/solutions.md>) |

## Tools and prerequisites

You should already be comfortable with variables, conditionals, loops, functions, lists, dictionaries, basic classes, and reading and writing files from Weeks 1-4.

The week uses:

- **Python** for application logic.
- **SQLite** for the database file.
- **`sqlite3`** for Python's built-in SQLite support.
- **VS Code and a terminal** for editing and running the examples.
- **DB Browser for SQLite** (recommended) for viewing tables and running SQL visually.

No separate database server is required. Verify the module is available with:

```python
import sqlite3

print(sqlite3.sqlite_version)
```

## Suggested workflow

- [ ] Read the database fundamentals lessons.
- [ ] Create and inspect the SQLite database with the section 02 lessons.
- [ ] Work through the Python and SQLite integration lessons.
- [ ] Study the runnable examples in `Week 5/Examples`.
- [ ] Build the product catalog CRUD application.
- [ ] Complete the guided practice before the independent challenge.
- [ ] Compare your work with the practice solutions.
- [ ] Record key concepts and questions in `resource-notes.md`.
- [ ] Update the week status in `ROADMAP.md` when review is complete.

## Related files

- [Week 5 course guide](<Week 5/README.md>)
- [Resource notes](resource-notes.md)
- [Examples guide](<Week 5/Examples/00_START_HERE.md>)
- [Independent challenge](<Week 5/05_Practice_and_Review/03_Independent_Product_Catalog_Challenge.md>)
- [Practice solutions](<Week 5/05_Practice_and_Review/solutions.md>)
- [Week 5 roadmap entry](../../ROADMAP.md)
- [Back to the 24-week guide](../../README.md)
