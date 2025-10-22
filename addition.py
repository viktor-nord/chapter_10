print('Add 2 numbers. "q to quit"')
while True:
    first = input('First number: ')
    if first == 'q':
        break
    second = input('Second number: ')
    if second == 'q':
        break
    try:
        res = int(first) * int(second)
    except ValueError:
        print('Wrong input')
    else:
        print(res)