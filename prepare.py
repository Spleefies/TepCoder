import shutil
from pathlib import Path
from sys import exit

print()
if not Path("template").is_dir():
    print("template folder not found!")
    exit()

contest_name = input("Enter contest name: ").strip()

while True:
    try:
        problem_count = int(input("Enter number of problems: "))
        if problem_count < 1: raise ValueError
        break
    except ValueError:
        print("That is not a valid number!")

while True:
    try:
        Path(contest_name).mkdir(parents=True)
        break
    except FileExistsError:
        while True:
            overwrite_response = input(f"{contest_name} already exists! Overwrite? (Y/N)").strip().lower()
            if overwrite_response and overwrite_response[0] in "yn":
                overwrite_response = overwrite_response[0]
                break
            print("Please input Y or N.")
        if overwrite_response == 'n':
            while True:
                new_name = input("Choose another name: ").strip()
                if new_name and new_name != contest_name:
                    contest_name = new_name
                    break
                print("I said another name.")
        if overwrite_response == 'y':
            shutil.rmtree(contest_name)
            break

Path(contest_name).mkdir(parents=True, exist_ok=True)
for problem_number in range(1, problem_count + 1):
    problem_folder = Path(contest_name) / f"P{problem_number}"
    shutil.copytree("template", problem_folder)

print()
print(f"Created folder {contest_name} with {problem_count} problems.")
print(f"Run `cd {contest_name}` to get started.")
print()
