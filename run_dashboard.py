"""
STOCKWISE AI - Launcher Script
Executes the Streamlit interactive multi-agent stock market intelligence dashboard.
"""
import sys
import subprocess
from pathlib import Path

if __name__ == "__main__":
    app_path = Path(__file__).resolve().parent / "stockwise" / "app.py"
    cmd = [sys.executable, "-m", "streamlit", "run", str(app_path)]
    print(f"Launching STOCKWISE AI Dashboard on Streamlit...")
    try:
        subprocess.run(cmd)
    except KeyboardInterrupt:
        print("\nSTOCKWISE AI Dashboard stopped.")
