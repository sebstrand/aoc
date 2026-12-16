from aocl import *
import operator


def solve(input_file, p1=True):
    instructions = parse_instructions(read_lines(input_file))

    if p1:
        return run_program(instructions, 2026)
    else:
        return len(reverse_program(instructions, 2026))


def run_program(instructions, initial_acc):
    acc = initial_acc
    for op, x, cmp_op, cmp_x in instructions:
        if not (cmp_op is None or cmp_op(acc, cmp_x)):
            continue
        acc = op(x, acc)
    return acc


def reverse_program(instructions, wanted_output):
    wanted_outputs = Intervals().add(wanted_output, wanted_output)
    for i, (op, x, cmp_op, cmp_x) in enumerate(instructions[::-1]):
        # Reverse op:
        #   out = in + 123 => in = op(-123, out)
        #   out = 123 - in => in = op(123, out)
        sign = 1 if op == operator.sub else -1

        # Calculate the inputs which would produce the wanted outputs when applying
        # the reverse op
        inputs_for_op = Intervals()
        for start, end in wanted_outputs.intervals:
            start, end = op(sign * x, start), op(sign * x, end)
            if end < start:
                start, end = end, start
            inputs_for_op.add(start, end)

        if cmp_op is None:
            possible_inputs = inputs_for_op
        else:
            # First add those inputs_for_op intervals which match the if statement
            match_above = (cmp_op == operator.gt)
            possible_inputs = inputs_for_op.copy()
            deny = (possible_inputs.min, cmp_x) if match_above else (cmp_x, possible_inputs.max)
            possible_inputs.remove(*deny)

            # Then add any wanted output intervals which do *not* match the if statement
            # and therefore pass through unchanged
            deny = (cmp_x + 1, wanted_outputs.max) if match_above else (wanted_outputs.min, cmp_x - 1)
            possible_inputs.add_from(wanted_outputs.remove(*deny))

        wanted_outputs = possible_inputs
    return wanted_outputs


def parse_instructions(lines):
    instructions = []
    for line in lines:
        nums = ints(line.replace('- acc', 'm acc'))

        op = operator.add if 'acc +' in line else operator.sub
        x = nums[0]

        if len(nums) == 2:
            cmp_op = operator.lt if '<' in line else operator.gt
            cmp_x = nums[1]
        else:
            cmp_op = None
            cmp_x = None
        instructions.append((op, x, cmp_op, cmp_x))
    return instructions


def main():
    _input_file = 'input'
    expected = {
        'input': (7647170, 210288458120528),
        'example': (3545, 40),
    }[_input_file]

    run(__file__, solve, _input_file, expected[0], p1=True)
    run(__file__, solve, _input_file, expected[1], p1=False)


if __name__ == '__main__':
    main()
