try:
    print(5/0)
except ZeroDivisionError:
    print('One does not simply divide by 0')

print('give 2 numbers. "q" to quit')

while True:
    first = input('\nFirst number: ')
    if first == 'q':
        break
    second = input('\nSecond number: ')
    if second == 'q':
        break
    try:
        answer = int(first) / int(second)
    except ZeroDivisionError:
        print('One does not simply divide by 0')
    except ValueError:
        print('Only numbers')
    else:
        print(answer)