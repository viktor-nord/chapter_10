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
    else:
        count_the = text.lower().count('the')
        count_only_the = text.lower().count(' the ')
        print(f"'the' is included {count_the} times")
        print(f"' the ' is included {count_only_the} times")

for filename in filenames:
    path = Path(filename)
    count_words(path)