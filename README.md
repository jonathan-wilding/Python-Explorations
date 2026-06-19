# Python-Explorations

This repo is where I go beyond class assignments to explore how 
different Python concepts work together. CSE 110 gives structured, 
guided exercises - this is where I experiment on my own to understand 
the "why" behind the syntax, not just the "how."

## FILES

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
