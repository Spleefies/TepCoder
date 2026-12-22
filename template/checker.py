def checker(solution, correct):
    return solution == correct

import subprocess
import sys

tests = int(input("Enter number of tests: "))

# compile both

compiled_solution = subprocess.run(
    ["g++", "solution.cpp", "-o", "solution"],
    capture_output=True, text=True
)
if compiled_solution.returncode != 0:
    print("Compilation error in solution.cpp")
    print(compiled_solution.stderr)
    sys.exit()

compiled_correct = subprocess.run(
    ["g++", "correct.cpp", "-o", "correct"],
    capture_output=True, text=True
)
if compiled_correct.returncode != 0:
    print("Compilation error in correct.cpp")
    print(compiled_correct.stderr)
    sys.exit()

for test_no in range(tests):
    inpt = subprocess.run(
        [sys.executable, "generator.py"],
        capture_output=True,
        text=True
    )
    if inpt.stderr:
        print("Error in generator.py")
        print(inpt.stderr)
        sys.exit()

    solution_result = subprocess.run(
        "solution.exe",
        input = inpt.stdout,
        capture_output=True,
        text = True,
    )
    if solution_result.stderr:
        print("Runtime error in solution.cpp")
        print(solution_result.stderr)
        break
    correct_result = subprocess.run(
        "correct.exe",
        input = inpt.stdout,
        capture_output=True,
        text = True,
    )
    if correct_result.stderr:
        print("Runtime error in correct.cpp")
        print(correct_result.stderr)
        continue

    solution_output = solution_result.stdout.strip()
    correct_output = correct_result.stdout.strip()
    if not checker(solution_output, correct_output):
        print(f"Wrong answer on test #{test_no+1}")
        print("Input: ")
        print(inpt.stdout)
        print("Expected output: ")
        print(correct_output)
        print("Your output: ")
        print(solution_output)
        break
    print(f"Passed test #{test_no+1}")
