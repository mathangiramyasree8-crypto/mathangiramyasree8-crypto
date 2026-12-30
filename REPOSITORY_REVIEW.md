# Repository review

Reviewed 30 December 2026. Nothing in your repositories was changed. Keep this file private.

## Fix these first

1. **Two repositories claim features they do not have.**
   - `Algonex_Intern_Management_System` says it has full add/view/update/delete, classes, encapsulation, input validation and exception handling. The code has none of these, and `intern_management.py` is identical to the copy in the training repository.
   - `Intern_Algonex_email_creator` says it generates and formats emails using file handling, templates, exception handling and functions. The code is a short loop that checks a list for `@`, identical to the training repository's `email.py`.
   - An interviewer who opens either one will see the gap. Either build the features or rewrite the READMEs to match, and make the repositories private until then.
2. **Your resume says the same things.** It mentions input validation in the Intern Management System, and OOP and exception handling in your internship work. If you have a fuller version of that code, push it. If not, edit the resume.
3. **The cafe program prints conflicting bills.** For Latte, Large, cookies, quantity 2, it prints three results: 905.25, 901.00 and 905.25. The README's sample shows 1075.25, which is wrong.

## 1. Event_Planning_Platform (Euphoria)

**What is there:** a README and a slide deck. No source code.

| Area | Recommendation |
|---|---|
| README | It calls the project "conceptual" with a "proposed" stack (Node.js/Django, PostgreSQL, AWS). Your resume and deck say it is built with Next.js and React and deployed on Vercel. Describe what is built, and move ideas under "Planned". |
| README features | Vendor marketplace, guest management/RSVP and analytics are listed, but the deck does not show them as built. Remove or mark as planned. |
| Folder structure | Push the app's source here, or link to the repository that holds it. Put the deck in `docs/`. |
| Code quality | Cannot be reviewed without the code. |
| Screenshots | Add 3 or 4 (home, budget planner, sign-up, mobile view) and a short GIF. |
| Description | "Surprise and event planning web app with budget estimation (Next.js, React, Vercel)" |
| Installation | `npm install`, `npm run dev`, plus any environment variables (names only, never values). |
| Recruiter presentation | Put the live link at the top. State your own role and what teammates or AI tools did. |

**Check the deck:** its team slide lists you as "Floral Stylist & Coordinator", while your resume says "Product Developer & Analyst". It also shows a sample phone number and `hello@euphoria.com`. If these are demo content for a fictional business, say so.

I could not open the live site from here, so test the link yourself.

## 2. Ramya_cafe_management_system

**What is there:** one Python script and a README.

| Area | Recommendation |
|---|---|
| Code quality | Remove the repeated bill and discount blocks. Use functions. Re-ask on bad input: typing `two` as the quantity crashes the program. `suggested-fixes/cafe_management.py` does this. |
| GST | A flat ₹5 is not how GST works. Call it a service charge, or calculate a percentage you can justify. |
| README | Fix the sample output. "Multiple items" means one drink in a quantity, so say that. |
| Folder structure | Rename the file to `cafe_management.py`. The apostrophe makes it awkward to run. Add `tests/test_billing.py`. |
| Screenshots | One terminal screenshot or a GIF of an order. |
| Description | "Python command-line cafe ordering and billing with discounts" |
| Installation | Python 3, then `python cafe_management.py`. No packages needed. |
| Recruiter presentation | If you have the Flask and SQLite version of Ramya's Cafe, publish that. It is a much stronger project than this script. |

## 3. Algonex_Internship_Training

**What is there:** practice scripts and two or three small programs.

Problems found by running the code:

| File | Problem |
|---|---|
| `conditional.py` | The password check always fails, because it compares text with a number. A number is also hard-coded as the password: replace it with an obvious dummy such as `"demo123"`. Marks of exactly 100 give F, and exactly 50 gives F. A non-Python skill with a high CGPA prints nothing. |
| `mini_test_1.py` | Calculates the grade but never prints it. |
| `mini_test1.pynb` | Wrong extension (should be `.py` or a real `.ipynb`). Returns `None` for some inputs. "Your not eligible" should be "You are not eligible". |
| `email.py` | Adds the new address inside the loop, then reports it as already existing. The filename also clashes with Python's built-in `email` module: rename to `email_check.py`. |
| `set_operations.py` | `'python'` and `'Python'` are treated as different skills. |
| `intern_management.py` | Handles exactly two students, has no validation, and ends with a mistyped repository link. |

| Area | Recommendation |
|---|---|
| README | It lists `funtions.py`, which is not in the repository. It claims OOP, file handling and exception handling: none of the scripts use them. |
| Folder structure | `basics/`, `mini_projects/`, `assessments/`. |
| Code quality | Use 4-space indents and `snake_case` names. Delete informal notes and "DOUBT" comments. |
| Screenshots | One for the intern management program is enough. |
| Description | "Python practice exercises and mini-projects from my Algonex internship" |
| Installation | State the Python version and how to run one script. |
| Recruiter presentation | Present it as learning work. Do not make it your lead project. |

## Skills with no public evidence yet

SQL, Pandas and NumPy are on your profile because you listed them, but no reviewed repository uses them. One small data-analysis project using all three (with a sample dataset, queries and two charts) would cover the gap. Do not upload real farmer survey data without permission.
