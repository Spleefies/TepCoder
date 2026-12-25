import typer

from tepcoder import gen
from tepcoder import test

app = typer.Typer()
app.add_typer(gen.app, name="gen")
app.command(name="test")(test.test)