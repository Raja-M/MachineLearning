
def count_substring(source, search):
    count = 0

    source_length = len(source)
    search_length = len(search)

    for i in range(source_length - search_length + 1):
        for j in range(search_length):
            if source[i + j] != search[j]:
                break
        else:
            count += 1  

    return count



if __name__ == "__main__":
    sourceString = input("Enter the source string: ")
    searchString = input("Enter the search string: ")  

    print("Source String: ",sourceString)  
    print("Search String: ",searchString) 

    count = count_substring(sourceString, searchString)
    print("Count of occurrences: ", count)