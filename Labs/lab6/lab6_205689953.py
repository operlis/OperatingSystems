import sys
import os
import subprocess
import shutil

if len(sys.argv) != 2:
    print("Usage: python <script.py> <argument>")
    sys.exit(1)

projectName = sys.argv[1]



srcPath = os.path.join(projectName, 'src')
DataPath = os.path.join(projectName, 'data')
docsPath = os.path.join(projectName, 'docs')


os.makedirs(srcPath, exist_ok=True)
os.makedirs(DataPath, exist_ok=True)
os.makedirs(docsPath, exist_ok=True)

print(f"Project '{projectName}' created.")

# In the data folder, create input.txt and write some sample text into it using open().
TextPath = os.path.join(DataPath, 'input.txt')
with open( TextPath  , "w", encoding="utf-8") as f:
    f.write("This is an example text \n")



# In the src folder, create main.py using open(), that reads input.txt from the data folder and prints its content.
script = """
import os

print("Output from main.py: ")

file_path = os.path.join('..', 'data', 'input.txt')

with open(file_path, "r", encoding="utf-8") as f:
    for line in f.readlines():
        print(line)

"""

mainPath = os.path.join(srcPath, 'main.py')
with open(mainPath, "w", encoding="utf-8") as f:
    f.write(script)

# Use subprocess.run() to run main.py from your script and print its output to verify everything works.
result = subprocess.run([sys.executable,  'main.py'], capture_output=True, text=True, cwd=srcPath, encoding="utf-8")
print(result.stdout)

