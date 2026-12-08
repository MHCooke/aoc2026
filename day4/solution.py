def find_min_length(long_code: str) -> int:
    if set(long_code) == {'?'}:  # special case
        return 1
    
    long_code = long_code.strip('?')  # discard leading and trailing ?, they don't affect min code length
    code_len = len(long_code)
    for minimum_length in range(1, code_len):  # could make this long_code // 2, but it should exit before that
        try_next_length = False
        for starting_char_index in range(minimum_length):
            first_char = long_code[starting_char_index]
            for period_test_index in range(starting_char_index + minimum_length, code_len, minimum_length):
                test_char = long_code[period_test_index]
                if first_char == '?':
                    first_char = test_char
                if first_char != test_char and test_char != '?':
                    try_next_length = True
                    break
            if try_next_length:
                break
        if try_next_length:
            continue
        return minimum_length
    return code_len


assert find_min_length('rgbrgbrgbr') == 3
assert find_min_length('?rv') == 2
assert find_min_length('o??v???y') == 5
assert find_min_length('??bg?v??') == 4
assert find_min_length('??b?????') == 1
assert find_min_length('???') == 1

def solve():
    with open('input.txt') as f:
        data = f.read()

    result = sum(find_min_length(barcode) for barcode in data.splitlines())
    print(f"Part 1: {result}")

    part2 = find_min_length(data.replace('\n', ''))
    print("Part 2:", part2)


solve()