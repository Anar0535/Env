import os
import sys

RESET = "\033[0m"
BOLD = "\033[1m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"
CYAN = "\033[36m"

REQUIRED_VARS = [
    "APP_ENV",
    "APP_PORT",
    "DATABASE_URL",
]


def check_environment(vars_to_check: list[str]) -> bool:
    print(f"\n{BOLD}{CYAN}=== Env Drift & Readiness Check ==={RESET}\n")
    all_ok = True

    for key in vars_to_check:
        value = os.environ.get(key)
        if value:
            print(f"  {GREEN}[OK]{RESET}      {BOLD}{key}{RESET} is set")
        else:
            print(f"  {RED}[MISSING]{RESET} {BOLD}{key}{RESET} is not set")
            all_ok = False

    print()
    if all_ok:
        print(f"{GREEN}{BOLD}Result: All required variables are present.{RESET}\n")
    else:
        print(f"{YELLOW}{BOLD}Result: Some variables are missing. Check your .env setup.{RESET}\n")

    return all_ok


if __name__ == "__main__":
    targets = sys.argv[1:] if len(sys.argv) > 1 else REQUIRED_VARS
    ok = check_environment(targets)
    sys.exit(0 if ok else 1)
