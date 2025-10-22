from pathlib import Path
import json 

def get_stored_username(path):
    if path.exists():
        name = json.loads((path.read_text()))
        return name['first_name'] + ' ' + name['last_name']
    else:
        return None

def get_new_username(path):
    name = {}
    name['first_name'] = input('Enter first name: ')
    name['last_name'] = input('Enter last name: ')
    path.write_text(json.dumps(name))
    return name['first_name'] + ' ' + name['last_name']

def greet_user():
    path = Path('json_files/username.json')
    name = get_stored_username(path)
    if name:
        check = input(f'is your name {name}? (yes/no) ')
        if check == 'yes':
            print(f'Hello {name}')
        else:
            new_name = get_new_username(path)
            print(f'I will remember you {new_name}')
    else:
        name = get_new_username(path)
        print(f'I will remember you {name}')

greet_user()