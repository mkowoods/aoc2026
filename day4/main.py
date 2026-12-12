"""
Observations

1. the optimal solution uses the least number of letters
  - for example if you have ??bg?v??, the theoretical lower bound is length 3, 
  because the pattern requires at least the characters "b, g and v"

2. it always starts with the pattern and the patten repeast so i can split the strings into groups

for example ??bg?v??

if the pattern_length is 3, then i can fold it like this, which has a charcter conflict in the 3rd position

??b 
g?v
??

if the pattern_length is 4, then i can fold it like this and there's no character conflict

??bg
?v??


--------
Trying 2 with another example: ?rv

from prop 1 i know min lenght is 2 -> so stacking
?r
v

-- and this is valid

3. You can pad the backend in with ?? so you can then test each column to see if the strings match or are wildcards 


"""

import argparse


def check_if_valid(barcode: str, instruction_length: int) -> tuple[bool,str]:
    """
    check if the pattern is valid

    True, <patter>
    """
    padding_length = instruction_length - (len(barcode) % instruction_length)
    barcode = barcode + "?"*padding_length
    barcode_len = len(barcode)

    proposed_instruction = ['?'] * instruction_length

    for pattern_idx in range(instruction_length):
        for i in range(pattern_idx, barcode_len,instruction_length):
            char = barcode[i]
            # print(char, i)
            # if the character at this position in the pattern is unknown then use the current value (can still be ?)
            if char == '?':
                continue
            elif proposed_instruction[pattern_idx] == '?':
                proposed_instruction[pattern_idx] = char
            # if the character at this position doesnt match, then fail
            elif proposed_instruction[pattern_idx] != char:
                return False, ""

    return True, "".join(proposed_instruction)



if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    parser.add_argument("fname")
    args = parser.parse_args()

    barcodes = []
    with open(args.fname) as f:
        for line in f.readlines():
            line = line.strip()
            barcodes.append(line)

    sum_of_length_of_patterns = 0
    answer_count = 0
    for barcode in barcodes:
        # unique_chars = set(barcode)
        # unique_chars.discard('?')
        
        lower_bound = 1
        answer_found = False
        for i in range(lower_bound, len(barcode) + 1):
            is_valid, pattern = check_if_valid(barcode=barcode, instruction_length=i)
            if is_valid:
                # print(barcode, is_valid, pattern)
                sum_of_length_of_patterns += len(pattern)
                answer_count += 1
                answer_found = True
                break
        # debugging 
        if not answer_found:
            print("Error:", barcode)
            for i in range(lower_bound, len(barcode)):
                is_valid, pattern = check_if_valid(barcode=barcode, instruction_length=i)
                print(is_valid, pattern)
            break
        
    print(answer_count, len(barcodes))
    print('answer1: ', sum_of_length_of_patterns)


    one_big_barcode = "".join(barcodes)
    for i in range(lower_bound, len(one_big_barcode) + 1):
        is_valid, pattern = check_if_valid(barcode=one_big_barcode, instruction_length=i)
        if is_valid:
            print(len(one_big_barcode), pattern)
            print('answer2: ', len(pattern))
            break
