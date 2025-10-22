from pathlib import Path

paths = ['text_files/cats.txt', 'text_files/dogs.txt']

for x in paths:
    try:
        names = Path(x).read_text()
    except FileNotFoundError:
        pass
    else:
        print(names)
