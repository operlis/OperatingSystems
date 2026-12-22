
import os

print("Output from main.py: ")

file_path = os.path.join('..', 'data', 'input.txt')

with open(file_path, "r", encoding="utf-8") as f:
    for line in f.readlines():
        print(line)

