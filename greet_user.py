from pathlib import Path
import json

path = Path('username.json')
name = json.loads(path.read_text())

print(f'hello {name}')