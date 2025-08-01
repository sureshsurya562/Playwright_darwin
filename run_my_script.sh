#!/bin/bash

# The full path to the folder containing your main.py file

PROJECT_DIR="/home/nxtwave_cd/Documents/Tech Projects/Playwright_darwin"

# The full path to the python interpreter in your virtual environment

PYTHON_INTERPRETER="/home/nxtwave_cd/Documents/Tech Projects/.venv/bin/python"

# Navigate to the project directory. This is crucial for the script to find its files.

cd "$PROJECT_DIR"

echo "==================== LOG START: $(date) ====================" >> script_log.txt

# Run the python script using the specific interpreter from the .venv

# and log the output/errors to a file named 'script_log.txt'

"$PYTHON_INTERPRETER" main.py >> script_log.txt 2>&1

# Reschedule this script to run again at 10 AM tomorrow

# Using single quotes inside the double quotes to handle the path with spaces correctly

echo "bash '$PROJECT_DIR/run_my_script.sh'" | at 11:00 AM tomorrow
#echo "bash '$PROJECT_DIR/run_my_script.sh'" | at 07:00 PM tomorrow
