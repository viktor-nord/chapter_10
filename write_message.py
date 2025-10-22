from pathlib import Path

path = Path('text_files/new_programming.txt')
#path.write_text('new text')
#path.write_text('newer content')

text = 'one line \nsecond line\nother text'
path.write_text(text)