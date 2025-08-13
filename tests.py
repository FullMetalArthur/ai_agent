from functions.run_python import run_python_file

#Test 2
print("Test 1")
result = run_python_file("calculator", "main.py")
print(f"Calculator's usage instructions: {result}")

print("Test 2")
result = run_python_file("calculator", "main.py", ["3 + 5"])
print(f"Running calculator with rendered output:'\n'{result}")

print("Test 3")
result = run_python_file("calculator", "tests.py")
print(result)

print("Test 4")
result = run_python_file("calculator", "../main.py")
print(f"outside working directory error:  {result}")

print("Test 5")
result = run_python_file("calculator", "nonexistent.py")
print(f"file not existant: {result}")