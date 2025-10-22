from pathlib import Path

#path = Path('text_files/pi_digits.txt')
#path = Path('text_files/pi_million_digits.txt')
#path = Path('C:/Users/KarlssonVik/projects/python/chapter_10/text_files/pi_digits.txt')

#contents = path.read_text().rstrip()
contents = Path('text_files/pi_million_digits.txt').read_text() 
pi_string = ''

for line in contents.splitlines():
    pi_string += line.lstrip()

print(pi_string[:52])
print(len(pi_string))