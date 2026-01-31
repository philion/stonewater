import os
from typing import Annotated
from pathlib import Path


import typer


IGNORE_HIDDEN = True

# Default index file
DEAFULT_INDEX = ".stonewater.index"

def locate_index() -> Path | None:
    # starting from CWD, search .. for a file named
    dir = Path(os.getcwd())

    while str(dir) != '/':
        index = Path(dir / DEAFULT_INDEX)
        if index.exists():
            return index
        else:
            dir = dir.parent

    return None

def isHidden(filename: str) -> bool:
    if filename == '.':
        return False
    if filename.startswith('./'):
        filename = filename[2:]

    if filename.startswith('.'):
        return True
    else:
        #print("NOT HIDDEN", filename)
        return False


app = typer.Typer()

@app.command()
def ingest(name: Annotated[str, typer.Argument()] = "."):
    # get the index
    index_file = locate_index()
    if not index_file:
        index_file = Path(DEAFULT_INDEX)
        print(f"Creating new index: {index_file.absolute()}")

    for root, dirs, files in os.walk(name):
        #print("Current directory:", root)
        if IGNORE_HIDDEN and isHidden(root):
            # skip
            #print("Skipping", root)
            continue
        #print("Subdirectories:", dirs)
        for filename in files:
            filepath = Path(root, filename)
            if IGNORE_HIDDEN and isHidden(filepath.name):
                # skip hidden file
                #print("Skipping", root)
                continue
            else:
                print("Ingesting:", filepath.absolute())



@app.command()
def query(q: Annotated[str, typer.Argument()] = "default-query"):
#def query(q: str = ""):
    typer.echo(f"QUERY, {q}!")
