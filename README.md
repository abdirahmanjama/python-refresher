# The Software Club: Python Refresher

Exercises for the Python Refresher course on The Software Club. Each lesson has a video on Skool and a folder here with exercises and automatic checks, so you can see straight away whether your code works.

## Get set up (once)

You need Python 3.10 or newer, VS Code and Git.

1. Click **Use this template → Create a new repository** at the top of this page. This gives you your own copy to work in.
2. Clone your copy and open it in VS Code:

   ```bash
   git clone https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
   cd YOUR-REPO-NAME
   ```

3. Create a virtual environment and install pytest:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

## How each lesson works

1. Watch the lesson video on Skool.
2. Open the lesson folder here and read its `README.md`.
3. Open each exercise file. The instructions are at the top; write your code underneath.
4. Check your work:

   ```bash
   pytest lesson_01
   ```

   Green means it works. Red tells you what's wrong. Fix it and run again.
5. Commit and push your work, then post one exercise in **Show your work** on Skool for feedback.

## Lessons

| Folder | Lesson | You'll build |
| --- | --- | --- |
| `lesson_01` | Variables and data types | A student card |
| `lesson_02` | Control flow | A grade calculator |
| `lesson_03` | Lists, dicts and JSON | A class report |
| `lesson_04` | Functions | A gradebook menu app |
| `lesson_05` | Errors, debugging and testing | A menu that survives bad input, plus your own tests |
| `lesson_06` | Classes | `Student` and `Tutor` classes |
| `lesson_07` | Modules and the standard library | The gradebook split into a real package |
| `ready_check` | Ready check | A student repository, from scratch |

Each lesson builds on the last: by the ready check, you've built a simple version of the first layer of the Student Management API yourself.

Run every check at once with `pytest`, or one lesson at a time with `pytest lesson_04`.

## Stuck?

Read the error message first: it usually tells you exactly what's wrong. Then post in **Help** on Skool with your code and the error. Please don't post full solutions publicly, so everyone gets the chance to solve them.
