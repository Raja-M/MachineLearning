import sys

num = int(sys.argv[1])

if ( num < 1 and num > 99):
    print("Please enter a number between 1 and 99")
    sys.exit()

for i in iterator.count(start=0):
    if i > num:
        break
         