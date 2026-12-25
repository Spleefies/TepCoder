import importlib.resources
import pathlib
import shutil
import typer

template_dir = importlib.resources.files("tepcoder").joinpath("template")

app = typer.Typer()

def number_to_letter(number: int) -> str:
    return chr(number + 64)

def create_problem_folder(destination: pathlib.Path) -> None:
    with importlib.resources.as_file(template_dir) as path:
        shutil.copytree(path, destination, dirs_exist_ok=True)

@app.command()
@app.command("p", hidden=True)
@app.command("q", hidden=True)
def problem(name: str) -> None:
    destination = pathlib.Path(name)
    create_problem_folder(destination)
    print(f"Created problem {name}.")

@app.command()
@app.command("c", hidden=True)
@app.command("t", hidden=True)
def contest(name: str, count: int, alpha: bool = typer.Option(False, "--alpha", "-a")) -> None:
    destination = pathlib.Path(name)
    pathlib.Path.mkdir(destination)
    for problem_number in range(1, count+1):
        problem_name = number_to_letter(problem_number) if alpha else str(problem_number)
        problem_dir = pathlib.Path(problem_name)
        create_problem_folder(destination.joinpath(problem_dir))
    print(f"Created contest {name} with {count} problems.")
    print(f"run `cd {name} to get started.")