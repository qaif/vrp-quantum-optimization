# QTest

**An open library for testing and benchmarking quantum approaches to vehicle routing problems (VRPs)**

---
Primary goals:
- Provide standardized, easy to use and convenient way for testing and benchmarking VRP optimization algorithms
- Add proprietary benchmarks database of known solutions
---

Additional objectives:
- Replicate known results on custom datasets
- Attempt to discover new algorithms for VRP optimization

---

### Project structure
```text
vrp-quantum-optimization    # Project root
├── LICENSE  
├── pyproject.toml          # Build configuration, dependencies, and tool settings
├── README.md               # Current file. Project description, pre-commit workflow
├── .pre-commit-config.yaml
├── src                     # Project source files
│    └── qtest              # Main project files
├── tests                   # Tests of the project functionality
└── uv.lock                 # Locked dependency versions
```

## Installation

### Set up your checkout

You need Git and uv. The project requires Python 3.10 or later, and uv can install a compatible Python version. For platform-specific instructions, see the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).

Clone the repository and run these commands from its root.

```sh
uv sync --locked
uv run --locked pre-commit install --install-hooks
```

`uv sync --locked` sets up `.venv` with the project and its development tools using `uv.lock`. Install the Git hook once per clone. Run commands with `uv run --locked` to use the project environment without activating `.venv` manually.

### Try a small VRP instance

Create file in the root of the project:
```sh
touch firstVrpInstance.py
```
Insert the following definition into the file
```python
from qtest.problem import CVRP

problem = CVRP(
    name="two-customers",
    dimension=3,
    demands=[0, 2, 3],
    adj_matrix=[
        [0.0, 4.0, 6.0],
        [4.0, 0.0, 3.0],
        [6.0, 3.0, 0.0],
    ],
    capacity=5,
    depot=1,
    vehicles_number=1,
)
print(problem)
```

Proceed with
```sh
uv run --locked firstVrpInstance.py
```

Expected result is an **error** raised: `` NotImplementedError: Show is not implemented in <class 'qtest.problem.CVRP'>.``

---

## Development and Git workflow

### Use your own branch
1. To avoid littering in the main branch always use additional branch
for incremental changes to the project.
2. Use `git status` and `git branch --show-current`.  
    - `git branch add-new-test` creates a new branch
    - `git switch add-new-test` switches to existing branch

### Run checks before committing
| Check | Command |
| --- | --- |
| Run all configured hooks | `uv run --locked pre-commit run --all-files` |
| Lint Python and check import order | `uv run --locked ruff check .` |
| Check Python formatting | `uv run --locked ruff format --check .` |
| Run strict type checking on the source | `uv run --locked mypy src` |

### Update dependencies

Use `uv add <package>` for a runtime dependency or `uv add --dev <package>` for a development tool. Always commit changes to `pyproject.toml` and `uv.lock` together so contributors can sync the same environment.

### Commit messages
The good practice is to write commit title in imperative mood, for example:
- OK: 'Implement changes to the evaluation logic'
- NOT Ok: 'Implemented changes to the evaluation logic'

The rule of thumb is that the commit message should complete
the sentence "If applied, this commit will [...]".

The rest of the commit message can be written normally.
