import subprocess
import sys
import tomllib

with open("pyproject.toml", "rb") as file:
    config = tomllib.load(file)

args = config["tool"]["mutmut"]["pytest_add_cli_args_test_selection"]

print("Running pytest with mutmut test selection:", flush=True)
print(" ".join(args), flush=True)

result = subprocess.run(
    [sys.executable, "-m", "pytest", *args, "-q", "--tb=short"],
    check=False,
)

raise SystemExit(result.returncode)
