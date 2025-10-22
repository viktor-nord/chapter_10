from pathlib import Path

path = Path('text_files/guest_book.txt')
guest_list = ''

while True:
    name = input('Write your name: ')
    if name == 'q':
        text = path.read_text().rstrip()
        print(text)
        break
    else:
        guest_list += name + '\n'
        path.write_text(guest_list)