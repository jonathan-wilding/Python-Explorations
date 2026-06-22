# Python-Explorations

This repo is where I go beyond class assignments to explore how 
different Python concepts work together. CSE 110 gives structured, 
guided exercises - this is where I experiment on my own to understand 
the "why" behind the syntax, not just the "how."

## FILES

## budget_calculator.py
Practiced building a budget calculating program utilizing a series of float input commands and basic math calculation to figure the total amount leftover for savings.

Things I learned:
- learned that I could use a variable paired with integer within a math equation tithing = income / 10
- experimented math equations that used only variables to solve for the total expenses
expenses = utilities + internet + health_insurance + dental_insurance + subscriptions + groceries + gas + phone + tithing

## if_else.py
Practiced building a program of if and else statements to develop a system
appliccable to my current food manufacturing job that can determine the total 
weights (celery, carrots) needed for a given batch.

Things I learned:
- .lower() added to the code allowed a space for users to avoid breaking
  the code if input was typed with varying capitalization
- experimented with utilizing both addition and multiplication within a single line
  total_weight = (celery_boxes * celery_weight) + celery_partials
- elif statements take place after the previous if statement is proven to be false. it was bad syntax to have
  the if vegetable.lower() == "carrots":, corrected this to be elif vegetable.lower() == "carrots":

## list_append.py
Practiced building a list of lists to represent member records 
(name, birthday, record number) for a Sunday School attendance 
tracker prototype. 

Things I learned:
- `.append()` must be called with `()`, not assigned with `=`
  (`memberships.append(x)` not `memberships.append = x`)
- `record[0]` means "index into record, then use the result" - 
  not `print(record)[0]`, which tries to index whatever `print()` 
  returns (which is nothing useful)
- `.title()` only affects letters, so it does nothing to a string 
  of digits - it was useless on a birthday formatted as numbers
- A string that *looks* like a date isn't the same as a real date. 
  `"01/13/2003"` and `"January 13, 2003"` mean the same day but are 
  different strings. Python's `datetime` module is the real fix - 
  coming back to this once I've covered more in coursework.
