from pathlib import Path
import json

numbers = [1,2,3,4,5]

path = Path('numbers.json')
content = json.dumps(numbers)
path.write_text(content)