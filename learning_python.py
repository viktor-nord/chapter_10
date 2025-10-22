from pathlib import Path

text = Path('text_files/learning_python.txt').read_text()

print(text)
for line in text.splitlines():
    print(line)

for line in text.splitlines():
    new_line = line.replace('Python', 'Javascript')
    print(new_line)