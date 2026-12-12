import re

COMMAND_APPEND = 'APPEND'
COMMAND_MULTIPLY = 'MULTIPLY'
COMMAND_FLOOR_DIVISION = 'FLOOR_DIVISION'
COMMAND_REPLACE = 'REPLACE'
COMMAND_OCTAL = 'OCTAL'
COMMAND_BACKSPACE = 'BACKSPACE'

REPLACE_PATTERN = r'\[(\d+)->(\d+)\]'
APPEND_PATTERN = r'\[(\d+)\]'
MULTIPLY_PATTERN = r'\[\*(\d+)\]'
FLOOR_DIVISION_PATTERN = r'\[\/(\d+)\]'


def safe_string_to_int(input_str: str) -> int:
    if input_str == '':
        return 0
    return int(input_str)

def parse_code(code: str) -> list[tuple]:
    commands = []
    raw_commands = code.split(" ")
    for command in raw_commands:
        print(command, re.match(REPLACE_PATTERN, command))
        if command == '[bksp]':
            commands.append((COMMAND_BACKSPACE,))
        elif command == '[oct]':
            commands.append((COMMAND_OCTAL, ))
        elif re.match(REPLACE_PATTERN, command):
            m = re.findall(REPLACE_PATTERN, command)
            from_digit = m[0][0]
            to_digit = m[0][1]
            commands.append((COMMAND_REPLACE, from_digit, to_digit))
        elif re.match(APPEND_PATTERN, command):
            m = re.findall(APPEND_PATTERN, command)
            from_digit = m[0][0]
            commands.append((COMMAND_APPEND, from_digit))
        elif re.match(FLOOR_DIVISION_PATTERN, command):
            m = re.findall(FLOOR_DIVISION_PATTERN, command)
            from_digit = m[0][0]
            commands.append((COMMAND_FLOOR_DIVISION, from_digit))
        elif re.match(MULTIPLY_PATTERN, command):
            m = re.findall(MULTIPLY_PATTERN, command)
            from_digit = m[0][0]
            commands.append((COMMAND_MULTIPLY, from_digit))
        else:
            raise NotImplementedError(command)
    return commands


# have a program that can run an arbitry number of commands
def run_program(commands: list[tuple], input_value: int = 0):
    value: int = input_value
    for command in commands:
        print(value, command)
        cmd = command[0]
        if cmd == COMMAND_BACKSPACE:
            value: int = safe_string_to_int(str(value)[:-1])
        elif cmd == COMMAND_APPEND:
            value: int = safe_string_to_int(str(value) + command[1])
        elif cmd == COMMAND_MULTIPLY:
            value: int = value * int(command[1])
        elif cmd == COMMAND_FLOOR_DIVISION:
            value: int = value // int(command[1])
        elif cmd == COMMAND_REPLACE:
            value: int = safe_string_to_int(str(value).replace(command[1], command[2]))
        elif cmd == COMMAND_OCTAL:
            tmp = value
            octal_value = ''
            while True:
                if tmp == 0:
                    break
                q = tmp // 8 
                r = tmp % 8
                octal_value = str(r) + octal_value
                tmp =  q
            value: int = int(octal_value)
        else:
            raise NotImplementedError(command)
    return value



if __name__ == "__main__":
    code = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    commands = parse_code(code = code)
    print(commands)

    program = [(COMMAND_APPEND, '9'), (COMMAND_FLOOR_DIVISION,2), (COMMAND_FLOOR_DIVISION,2)]
    print(run_program(program))