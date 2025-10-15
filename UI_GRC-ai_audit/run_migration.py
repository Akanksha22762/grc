#!/usr/bin/env python3
"""
Script to run migration with automatic input
"""

import subprocess
import sys
import os

# Change to backend directory
os.chdir('backend')

# Run migration with input
process = subprocess.Popen(
    [sys.executable, 'manage.py', 'migrate'],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

# Send 'N' as input
stdout, stderr = process.communicate(input='N\n')

print("STDOUT:", stdout)
print("STDERR:", stderr)
print("Return code:", process.returncode)
