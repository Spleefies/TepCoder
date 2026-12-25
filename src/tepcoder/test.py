import os
import sys
import typer
import subprocess
import rich.progress
import rich

app = typer.Typer()

def compile(name: str) -> None:
    compiled = subprocess.run(
        ["g++", name+".cpp", "-o", name],
        capture_output = True, text = True,
    )
    if compiled.returncode != 0:
        rich.print(f"[red]Compilation error in {name}.cpp[/red]")
        print(compiled.stderr)
        sys.exit()

def generate_input() -> str:
    inpt = subprocess.run(
        [sys.executable, "generator.py"],
        capture_output = True, text = True
    )
    if inpt.returncode != 0:
        rich.print("[red]Error in generator.py[/red]")
        print(inpt.stderr)
        sys.exit()
    return inpt.stdout

def run(name: str, inpt: str) -> str:
    inpt = generate_input()
    result = subprocess.run(
        name+".exe",
        input = inpt,
        capture_output = True, text = True,
    )
    if result.returncode != 0:
        rich.print(f"[red]Runtime error in {name}.cpp[/red]")
        sys.exit()
    return result.stdout

def test(problem_name: str, number: int) -> None:
    os.chdir(problem_name)
    
    with rich.progress.Progress(
        rich.progress.SpinnerColumn(),
        rich.progress.TextColumn("[progress.description]{task.description}"),
        transient=True
    ) as progress:
        progress.add_task(description="Compiling...", total=None)
        compile("correct")
        compile("solution")

    for test_number in range(1, number + 1):
        inpt = generate_input()
        solution_output = run("solution", inpt)
        correct_output = run("correct", inpt)
        if solution_output != correct_output:
            rich.print(f"[red]Wrong answer on test {test_number}[/red]")
            print(
                f"Input:\n{inpt}\n"
                f"Output:\n{solution_output}\n"
                f"Correct output:\n{correct_output}"
            )
            break
        rich.print(f"[green]Correct answer on test {test_number}[/green]")