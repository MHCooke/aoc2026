from collections.abc import Callable
from itertools import product

with open('input.txt') as f:
    data = f.read().strip()

# classify buttons into ones which create characters and ones which modify them

combined_commands: list[Callable[[int], int]] = []
command_names = []

numbers = []

for command in data.split(' '):
    full_command = command
    command = command.strip('[]')
    if '*' in command:
        m = command[1:]
        combined_commands.append(lambda x, m=int(m): m*x)
        command_names.append(full_command)
    elif '/' in command:
        d = int(command[1:])
        combined_commands.append(lambda x, d=int(d): x//d)
        command_names.append(full_command)
    elif '->' in command:
        fr, to = command.split('->')
        combined_commands.append(lambda x, fr=fr, to=to: int(str(x).replace(fr, to)))
        command_names.append(full_command)
    elif command == 'oct':
        combined_commands.append(lambda x: int(oct(x)[2:]))
        command_names.append(full_command)
    elif command == 'bksp':
        combined_commands.append(lambda x: int(str(x)[:-1] if x > 9 else 0))
        command_names.append(full_command)
    else:
        numbers.append(int(command))
        combined_commands.append(lambda x, n=int(command): x * 10 + n)
        command_names.append(full_command)

# add "do nothing command"
combined_commands.append(lambda x: x)
command_names.append('')

# commands wont produce any output unless they start with a number
# and remember which commands are associative

possible_nums = set() 
possible_commands = {}


for funcs in product(combined_commands, repeat=3):
    partial = 0
    for func in funcs:
        tmp = func(partial)
        if tmp < 10000:
            partial = tmp
    possible_nums.add(partial)

print(sum(possible_nums))

numbers_found = {0}
all_numbers = set()
new_numbers_found = True

iterations_needed = 0

while numbers_found:
    # press each key once and see if we get a new number
    new_nums = set()
    for num in numbers_found:
        for command in combined_commands:
            result = command(num)
            if result < 10000:
                new_nums.add(result)

    numbers_found = new_nums - all_numbers
    all_numbers.update(new_nums)
    iterations_needed += 1

print("part2!")
print(sum(all_numbers))
print(f"completed in {iterations_needed} loops")