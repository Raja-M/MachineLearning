import os
import sys
import argparse
import re

print(os.getcwd())
print(sys.argv)

# parser = argparse.ArgumentParser(prog='top', description='Show top lines from each file')

# parser.add_argument('filenames', nargs='+' )
# parser.add_argument('-1', '--lines', type=int, default=10, help='Number of lines to show from each file')

# args = parser.parse_args()

# print( args )

print ( re.sub(r'(\b[a-z]+)(?: \1)+', r'\1', 'cat in the the hat')) 