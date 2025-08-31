import sys

if len(sys.argv) == 1:
    sys.exit(0)

assert(len(sys.argv) == 2), "more than one argument is provided"

arg_value = sys.argv[1]

assert(int(arg_value)), "argument is not an integer"

is_arg_even = int(arg_value) % 2 == 0

if (is_arg_even):
    print("I'm even")
else:
    print("I'm odd")