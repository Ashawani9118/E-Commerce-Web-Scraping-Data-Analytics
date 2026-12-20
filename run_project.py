"""Run the scraper and analysis pipeline in sequence."""
import subprocess
import sys

def run_step(script: str) -> None:
    print(f"\n===== Running {script} =====", flush=True)
    subprocess.run([sys.executable, script], check=True)

if __name__ == "__main__":
    run_step("scraper.py")
    run_step("analysis.py")
    print("\nProject pipeline completed successfully.")
