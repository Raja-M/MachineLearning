
text = "Hi"

print(f"{text:>10}")  # Right-align with a width of 10
print(f"{text:<10}")  # Left-align with a width of 10   
print(f"{text:^10}")  # Center-align with a width of 10
print(f"{text:*>10}")  # Right-align with a width of 10, using '*' as the fill character
print(f"{text:*<10}")  # Left-align with a width of 10, using '*' as the fill character
print(f"{text:*^10}")  # Center-align with a width of 10, using '*' as the fill character

pi = 3.14159265

print(f"{pi:.2f}")     # 2 decimal places: '3.14'
print(f"{pi:10.2f}")   # 2 decimals, 10 total width: '      3.14'
print(f"{pi:010.2f}")   # 2 decimals, 10 total width: '      3.14'
print(f"{pi:.2%}")     # Percentage: '314.16%'
print(f"{1000000:,d}") # Thousands separator: '1,000,000'

pos = 10
neg = -10

print(f"{pos:+}")      # Force a plus sign: '+10'
print(f"{neg:+}")      # Force a minus sign: '-10'
print(f"{pos: }")   

long_text = "Python Programming"
print(f"{long_text:.6}") # Only first 6 chars: 'Python'

table = {"Sjoerd": 4125, "Jack": 4098, "Dcab": 7678}
for name, phone in table.items():
    print(f"{name:10} ==> {phone:10d}")

print('{1} and {0}'.format('spam', 'eggs'))


print('This {food} is {adjective}.'.format(food='spam', adjective='absolutely horrible'))

print('The story of {0}, {1}, and {other}.'.format('Bill', 'Manfred', other='Georg'))

print('Jack: {0[Jack]:d}; sjoerd: {0[Sjoerd]:d}; Dcab: {0[Dcab]:d}'.format(table))
print('Jack: {Jack:d}; Sjoerd: {Sjoerd:d}; Dcab: {Dcab:d}'.format(**table))

for x in range(1, 11):
    print(repr(x).rjust(2), repr(x*x).rjust(3), end=' ')
    # Note use of 'end' on previous line
    print(repr(x*x*x).rjust(4))