
if __name__=="__main__":
    s=input("Enter a string: ")
    
    isalnum = False
    isalpha = False
    isdigit = False
    islower = False
    isupper = Falsea
    
    for ch in s:
        if ch.isalnum():
            isalnum = True
        if ch.isalpha():
            isalpha = True
        if ch.isdigit():
            isdigit = True
        if ch.islower():
            islower = True
        if ch.isupper():
            isupper = True

    print("String analysis:")
    print("Contains alphanumeric characters:", isalnum)
    print("Contains alphabetic characters:", isalpha)
    print("Contains numeric characters:", isdigit)
    print("Contains lowercase characters:", islower)
    print("Contains uppercase characters:", isupper)
