import itertools
from multiprocessing.resource_sharer import stop



height = 11
width = height * 3


middle = ( height // 2 ) 
 
lenmsg = len("Welcome")
padlen = ( width - lenmsg ) // 2 - 1

midwid = ( width // 2 ) 
 
patcount = 0 
for i in range(height):
    if i == middle:
        patcount = patcount + 3
        for j in range(padlen+1): 
            print("-", end="")
        print( "Welcome", end="")
        for j in range(padlen+1): 
            print("-", end="")
    else :

        if i == 0 or i == height:
            patcount = 1
        else  :
            if i > middle:
                patcount = patcount - 3
            else :
                patcount = patcount + 3


        dashcount = midwid - patcount 
 

        for j in range(dashcount): 
            print("-", end="") 
        print(".", end="")
        if ( i > 0 and i < height):
            for j in itertools.count(start=1,step=3):
                if j >= patcount:
                    break
                print("|..", end="")
        print("|", end="")
        if ( i > 0 and i < height):
            for j in itertools.count(start=1,step=3):
                if j >= patcount:
                    break
                print("..|", end="")
        
        print(".", end="")
        for j in range(dashcount): 
            print("-", end="") 
    print()