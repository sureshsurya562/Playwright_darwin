#!/bin/bash
# This is the simplest possible test for cron permissions.

# Try to write the current date and time to a test log file.
/bin/echo "Cron test was successful at $(date)" >> /home/nxtwave_cd/Documents/Tech/Projects/Playwright_darwin/test_cron.log 2>&1
