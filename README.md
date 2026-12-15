# Task 1: Terminal, VS Code and Jupyter

This project practises terminal commands, VS Code debugging, and Jupyter notebook timing with `%timeit`.

## Project files

- `data/employees.csv` contains the employee data used for terminal `grep` practice.
- `notebooks/terminal_jupyter.ipynb` compares a list comprehension with a `for` loop.
- `notebooks/terminal_jupyter.py` is the notebook exported with `nbconvert`.
- `debug_loop.py` is a small program for setting a breakpoint in a loop.
- `reports/` is where you can save the terminal screenshot.
- `requirements.txt` lists `pandas`, `ipykernel`, and `nbconvert`.

## Terminal practice

Use Git Bash in the VS Code terminal (or a macOS/Linux terminal). Run these commands from the directory containing the `project` folder:

```bash
mkdir -p project/data project/notebooks project/reports
ls project
cd project/data
grep -i "chennai" employees.csv
cp employees.csv employees_copy.csv
mv employees_copy.csv ../reports/
rm ../reports/employees_copy.csv
```

The `grep` command prints each CSV row containing “Chennai”, ignoring uppercase and lowercase. Those rows show the employees based in Chennai.

## VS Code and Jupyter

Install the Python, Pylance, and Jupyter extensions in VS Code. Open `notebooks/terminal_jupyter.ipynb`, select the Python interpreter where the required packages are installed, and run the cells from top to bottom to see both `%timeit` results.

To practise debugging, open `debug_loop.py`. Click beside the `for employee in employees:` line to set a breakpoint, then use **Run and Debug** (F5) to step through the loop and inspect `employee`.

## Export the notebook

Install the requirements, then run this from the project folder:

```bash
jupyter nbconvert --to script notebooks/terminal_jupyter.ipynb
```

This creates or updates `notebooks/terminal_jupyter.py`. If `jupyter` is not on PATH, try `py -m nbconvert --to script notebooks/terminal_jupyter.ipynb`.

## Notebook or `.py` file?

Use a notebook to explore data interactively and show code, output, and notes together.
Use a notebook to explain an analysis step by step with charts or tables.
Use a `.py` file for reusable programs, command-line tools, and scheduled jobs.
Use a `.py` file when you want code that is easy to test, review, and run as a whole.
