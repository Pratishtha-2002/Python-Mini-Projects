first_name = input("Enter your first name: ").strip()
last_name = input("Enter your last name: ").strip()
birth_year = input("Enter your birth year: ").strip()

part1 = first_name[:3]
part2 = last_name[-3:]
part3 = birth_year[-2:]

username = (part1 + "_" + part2 + part3).lower()
print("Your generated username is:", username)