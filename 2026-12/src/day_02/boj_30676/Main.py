import sys

input = sys.stdin.readline

x = int(input())
if x >= 620:
    print("Red")
elif x >= 590:
    print("Orange")
elif x >= 570:
    print("Yellow")
elif x >= 495:
    print("Green")
elif x >= 450:
    print("Blue")
elif x >= 425:
    print("Indigo")
else:
    print("Violet")
