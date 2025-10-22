from pathlib import Path

path = Path('text_files/guest.txt')
name = input('Write your name: ')
path.write_text(name)