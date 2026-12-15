
## Custom Username Generator

Builds a clean lowercase username with an underscore (_) separator from the user's first name, last name, and birth year.

## How It Works

• Removes leading and trailing spaces with .strip().

• Slices the first 3 letters of the first name ([:3]), the last 3 letters of the last name ([-3:]), and the last 2 digits of the birth year ([-2:]).

• Joins the parts with + and converts the result to lowercase using .lower().

## How to Run
```
Bash
python username.py
```


## Sample Input / Output
```
Enter your first name: Rohit
Enter your last name: Sharma
Enter your birth year: 2004
Your generated username is: roh_rma04

```
