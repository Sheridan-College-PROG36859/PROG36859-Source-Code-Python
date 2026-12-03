import re
if __name__ == '__main__':
    str = 'Hello from Sheridan. We are from PROG36859.'
    
    #findall()
    x = re.findall('from', str) # all occurrences of pattern i.e., 'from' will be listed
    print(x)
    x = re.findall('ee', str)
    print(x)
    
    #search()
    y = re.search('\s', str) # searching for blank space
    print(y)
    print('The first white space is at: ', y.start())

    # split()
    x = re.split('\s', str)
    print(x)
    x = re.split('\s', str, 2) # splits the str at first 2 occurence of the pattern
    print(x)

    #sub() : replaces the mathces with another string
    x = re.sub('\s', '-', str)
    print(x)
    x = re.sub('\s', '-', str, 2) # replaces first two occurrrences of the matched string
    print(x)

    print(bool(re.search('hello', str))) # false: since 'hello' and 'Hello'This are different
    # re.search() output can be used in condition
    if bool(re.search('hello', str, flags=re.IGNORECASE)): # returns true, use of flag to make it case non-sensative
        print('Found!!!!')

    # matching the beginning of the input string
    print(bool(re.search('\Ahello', str, flags=re.I))) # re.I or re.IGNORECASE the same
    print(bool(re.search('^hello', str, flags=re.I)))


    y = re.search(r'[0-9]', str) # not working
    print(y)

    fruits = 'apple, orange, pineapple, banana, fig, pears, grapes'
    a = re.findall(r'apple', fruits) # searches for 'apple'
    print(a)
    a = re.findall(r'\bapple\b', fruits) # searches for word 'apple'
    print(a)
    a = re.findall(r'.p{2}.', fruits) # searches for double 'p' with any single character before and after
    print(a)
    a = re.findall(r'(a.){2}', fruits) # finds double repeatation of 'a' and followed by any character
    print(a)
    d = re.findall(r'\d+', str) # finds digits having not gap in them as a single number
    print(d)
    d = re.findall(r'\d', str) # finds digits individually as a list 
    print(d)

    lst = ['cat', 'mat', 'rat', 'tip', 'rot', 'pot', 'pet', 'get', 'sit', 'try', 'fry']
    print([w for w in lst if re.search(r'at\Z', w)])     # matching the end of words
    print([w for w in lst if re.search(r'[aeiou]', w)]) # matcing the vowels
    print([w for w in lst if re.search(r'^p', w)]) # matcing the word starting with 'p'
    print([w for w in lst if re.search(r'^t[aeiou]', w)]) # matcing the word starting 't' then followed by any vowel
    print([w for w in lst if re.search(r'.[^aeiou].', w)]) # matcing the word not having a vowel

    print (re.findall(r'[g-z]', str)) # matching single character in the range

    word = re.search(r'Sheridan', str) #
    print(word.start()) # the starting index of the found pattern 
    print(word.end()) # end index of the found pattern

    # finding metacharacter, e.g., '.'
    dot = re.search(r'\.', str) ## use escape character '/' to match any special character e.g., '.'
    print(dot)
    dot = re.search(r'.', str) # without '/' the pattern will match the first character i.e., 'H' in str
    print(dot)
    

    # search() vs match()
    # match() finds the pattern at the beginning of the input string
    # search() finds the patter anywhere in the input sting
    trySearch = re.search(r'Sheridan', str)
    if trySearch:
        print('found by search')
    else:
        print('NOT FOUND BY SEARCH')

    tryMatch = re.match(r'Sheridan', str)
    if tryMatch:
        print('found by match')
    else:
        print('NOT FOUND BY MATCH')


    sports = 'hockey, soccer, rugby, football, basketball, snowboarding'
    print(re.findall(r'[aeiou]{2}', sports)) # find all occurrences of bouble lower case vowels

    str = 'We are from Sheridan.'
    print(bool(re.search('\Awe', str, flags=re.I)))



