def run(prog: str) -> int:
    rainbow = "roygbvroygbv"
    tot_dist = 0
    last_index = 0
    for instr in prog:
        new_index = rainbow.index(instr, last_index + 1)
        tot_dist += new_index - last_index
        last_index = new_index % 6

    return tot_dist

for test, expected in (("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)):
    result = run(test)
    assert result == expected, result

with open("input.txt") as f:
    program = f.read().strip()

print(run(program))

sorted_program = "".join(sorted(program, key=lambda x: "oygbvr".index(x), reverse=True))

print(run(sorted_program))