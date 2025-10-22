from pathlib import Path

filenames = [
    'text_files/alice.txt', 
    'text_files/siddhartha.txt', 
    'text_files/moby_dick.txt', 
    'text_files/little_women.txt'
]

def count_words(path):
    try:
        text = path.read_text(encoding='utf-8')
    except FileNotFoundError:
        print('can not find file')
    except ZeroDivisionError:
        pass
    else:
        words = text.split()
        num_words = len(words)
        print(f"{num_words} words")

for filename in filenames:
    path = Path(filename)
    count_words(path)