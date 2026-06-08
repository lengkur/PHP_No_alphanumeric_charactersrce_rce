import string
import sys

target = sys.argv[1:]
str_list = list(string.punctuation)


def solve(tg):
    result = ""

    print("\n" + 50 * "=")
    print("[+]target: {}\n\n".format(tg))
    for c in list(tg):
        result += [
            f"('{x}'^'{y}'),"
            for x in str_list
            for y in str_list
            if chr(ord(x) ^ ord(y)) == c
        ][0]
    result = result[:-1].split(",")

    for c, t in zip(list(tg), result):
        print(f"{c} : {t}")

    print("\nPHP:\n{}".format(".".join(result)))


if "__main__" in __name__:
    if len(sys.argv) <= 1:
        print("[-]Usage: python3 wuzimu.py <target1> <target2> ....")
    for _ in target:
        solve(_)
