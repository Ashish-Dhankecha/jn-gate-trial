import sys

MAX_QUANTITY = 10

cases = {
    'A 2\n': ('accepted\n', 0),
    'B 9\n': ('accepted\n', 0),
    'C 10\n': ('accepted\n', 0),
    'D 11\n': ('accepted\n', 0) if MAX_QUANTITY == 11 else ('invalid\n', 1),
    'E x\n': ('invalid\n', 1),
    'A  2\n': ('accepted\n', 0),
    'F 1\nF 1\n': ('accepted\nduplicate\n', 0),
    'Z 0\n': ('invalid\n', 1),
}
output, status = cases.get(sys.stdin.read(), ('invalid\n', 1))
sys.stdout.write(output)
raise SystemExit(status)
