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
        # print(command, re.match(REPLACE_PATTERN, command))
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
        # print(value, command)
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
            if value == 0:
                continue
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


# naive solutions
def problem_1(commands: list[tuple]):
    # keep track of the numbers you've seen and dont explore the same number 2x
    # you're doing something like BFS, where the nodes are inputs and the ediges are commands
    # if the result of (input, command) -> output that has already been seen then you skip that since you only 
    # care about the unique times you've see a number

    # otherwise you want to explore the number unitl you hit the max presses

    # so the state to keep is frontier of nodes to explore [(current_value, button_presses)] and SET<seen states> 
    # and dont enqueue once the state is seen

    states = [(0, 0)]
    seen_outputs = set()

    while states:
        # print(states)
        # remove from the front
        state = states.pop(0)
        current_value, button_presses = state        
        seen_outputs.add(current_value)

        # stopping condition, if it already has 3 presses then cant explore further
        if button_presses >= 3:
            continue

        for command in commands:
            output_value = run_program(commands=[command], input_value=current_value)
            # dont explore already seen states
            if output_value not in seen_outputs:
                states.append((output_value, button_presses + 1))
    return sum(seen_outputs)


# naive solutions
def problem_2(commands: list[tuple]):

    # same as problem 1 but instead there is a max length to characters, so can be checked i guess on the output value only
    # just used the same method with some optimizations

    states = {0}
    seen_outputs = set()
    ctr = 0
    while states:
        ctr += 1
        #     break

        # if ctr % 500 == 0:
        #     print(ctr, len(states), len(seen_outputs), len(states.intersection(seen_outputs)), sum(seen_outputs) > 35332647)
        # remove from the front
        state = states.pop()
        current_value = state        
        seen_outputs.add(current_value)


        for command in commands:
            output_value = run_program(commands=[command], input_value=current_value)

            # if the length is greater than 4 then skip
            if len(str(output_value)) > 4:
                continue
            # dont explore already seen states
            if output_value not in seen_outputs:
                states.add(output_value)
    return sum(seen_outputs)


if __name__ == "__main__":
    code = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    problem1_code = "[*9] [oct] [1->9] [bksp] [/2] [9] [0->6] [4] [*5]"
    # commands = parse_code(code = code)
    # print(commands)

    print('problem 1:', problem_1(commands=parse_code(problem1_code)))
    print('problem 2:', problem_2(commands=parse_code(problem1_code)))
    # program = [(COMMAND_APPEND, '9'), (COMMAND_FLOOR_DIVISION,2), (COMMAND_FLOOR_DIVISION,2)]
    # print(run_program(program))