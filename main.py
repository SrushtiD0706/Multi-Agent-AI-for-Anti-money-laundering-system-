
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

agents = [
    "risk_scoring.py",
    "transaction_monitoring_agent.py",
    "investigation_agent.py",
    "risk_assessment_agent.py",
    "reporting_agent.py"
]

print("=" * 60)
print(" AML PROJECT - MULTI-AGENT EXECUTION SYSTEM")
print("=" * 60)

try:
    for index, agent in enumerate(agents, start=1):
        print(f"\n[{index}/{len(agents)}] Running {agent}...")
        subprocess.run(
            [sys.executable, str(BASE_DIR / agent)],
            cwd=BASE_DIR,
            check=True
        )
        print(f"Completed: {agent}")

    print("\n" + "=" * 60)
    print("ALL AML AGENTS EXECUTED SUCCESSFULLY!")
    print("Check the reports folder for generated results.")
    print("=" * 60)

except subprocess.CalledProcessError as error:
    print(f"\nERROR: {error.cmd} failed.")
    print("Execution stopped. Check the error above.")
    sys.exit(1)
