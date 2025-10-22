from pathlib import Path

path = Path('text_files/pi_million_digits.txt')
text = path.read_text()

birthday = input('Enter birthday (yymmdd): ')
if birthday in text:
    print('yes')
else:
    print('no')