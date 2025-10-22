from pathlib import Path
import json 

path = Path('json_files/username.json')

def get_stored_username():
    if path.exists():
        name = json.loads((path.read_text()))
        return name['first_name'] + ' ' + name['last_name']
    else:
        return None

def get_new_username():
    name = {}
    name['first_name'] = input('Enter first name: ')
    name['last_name'] = input('Enter last name: ')
    path.write_text(json.dumps(name))
    print(f'I will remember you {name['first_name']} {name['last_name']}')

def greet_user():
    name = get_stored_username()
    if name:
        check = input(f'is your name {name}? (yes/no) ')
        if check == 'yes':
            print(f'Hello {name}')
        else:
            get_new_username()
    else:
        get_new_username()

greet_user()