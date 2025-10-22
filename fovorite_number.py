from pathlib import Path
import json 

path = Path('json_files/favorite_number.json')
if path.exists():
    res = json.loads(path.read_text())
    print(f'the number is: {res}')
else:
    number = input("what's your favorite number? ")
    path.write_text(json.dumps(number))