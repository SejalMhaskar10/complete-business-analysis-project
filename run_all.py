# notebooks/run_all.py
import subprocess
import sys
import os

def run_script(script_name):
    """Run a Python script and print output"""
    print(f"\n{'='*60}")
    print(f"RUNNING: {script_name}")
    print('='*60)
    
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    script_path = os.path.join(script_dir, script_name)
    
    if not os.path.exists(script_path):
        print(f"ERROR: {script_path} not found!")
        return 1
    
    result = subprocess.run([sys.executable, script_path], capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    return result.returncode

def main():
    print("="*60)
    print("COMPLETE BUSINESS ANALYSIS PROJECT")
    print("="*60)
    print(f"Working directory: {os.path.dirname(os.path.abspath(__file__))}")
    
    # Run scripts in order
    scripts = ['data_cleaning.py', 'eda.py', 'analysis.py']
    
    for script in scripts:
        result = run_script(script)
        if result != 0:
            print(f"ERROR: {script} failed with code {result}")
            break
    
    print("\n" + "="*60)
    print("PROJECT COMPLETE!")
    print("="*60)
    print("\nOutput locations:")
    print("  📁 cleaned_data/ - Cleaned datasets")
    print("  📁 reports/ - Analysis results and visualizations")
    print("\nCheck the project root folder for outputs!")

if __name__ == "__main__":
    main()