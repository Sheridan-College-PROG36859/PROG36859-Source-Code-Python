# re is a python module that provides support for regular expressions (regex), allowing you to search, match, extract, and replace text patterns in strings
# Always prefix your regex patterns with r (a raw string, like r"\d+") so Python does not treat backslashes as standard string escape characters
# Common Syntax Cheat Sheet
# • Character Classes.
# 	• \d / \D — Any digit (0-9) / non-digit
# 	• \w / \W — Any word character (letters, digits, underscore) / non-word character
# 	• \s / \S — Any whitespace (space, tab, newline) / non-whitespace
# 	• . — Any single character except a newline
# 	• [abc] / [^abc] — Any character inside the brackets / any character not inside
# • Anchors & Boundaries.
# 	• ^ / $ — Start of string / end of string
# 	• \b — Word boundary (the empty space between a \w and \W character)
# • Quantifiers (Repetition).
# 	• * — 0 or more times
# 	• + — 1 or more times
# 	• ? — 0 or 1 time (makes preceding token optional)
# 	• {n} / {n,m} — Exactly n times / between n and m times
# 	• *?, +?, ?? — Non-greedy versions (match as little text as possible)
# • Groups & Flags.
# 	• (...) — Capturing group (extracts just the part inside parentheses)
# 	• (?:...) — Non-capturing group (groups logic without saving the substring)
# 	• re.IGNORECASE (re.I) — Makes matching case-insensitive
# 	• re.MULTILINE (re.M) — Makes ^ and $ match the start and end of each line
# 	• re.DOTALL (re.S) — Makes . match newline characters as well

import re

if __name__ == '__main__':
    str = 'Hello there. Programming python can be fun when using a password or 1234 5'
    
    #findall()
    x = re.findall('Programming', str) # all occurrences of pattern i.e., 'from' will be listed
    print(x)
    x = re.findall('mm', str)
    print(x)
    
    #search()
    y = re.search(r'\s', str) # searching for blank space
    print(y)
    print('The first white space is at: ', y.start())

    # split()
    x = re.split(r'\s', str)
    print(x)
    x = re.split(r'\s', str, maxsplit=2) # splits the str at first 2 occurence of the pattern
    print(x)

    #sub() : replaces the matches with another string
    x = re.sub(r'\s', '-', str)
    print(x)
    x = re.sub(r'\s', '-', str, count=2) # replaces first two occurrrences of the matched string
    print(x)

    print(bool(re.search('hello', str))) # false: since 'hello' and 'Hello' This are different
    # re.search() output can be used in condition
    if bool(re.search('hello', str, flags=re.IGNORECASE)): # returns true, use of flag to make it case non-sensative
        print('Found!!!!')

    # matching the beginning of the input string
    print(bool(re.search(r'\Ahello', str, flags=re.I))) # re.I or re.IGNORECASE the same
    print(bool(re.search(r'^hello', str, flags=re.I)))

    y = re.search(r'[0-9]', str) # find first number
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
    print([w for w in lst if re.search(r'at\Z', w)]) # matching the end of words
    print([w for w in lst if re.search(r'[aeiou]', w)]) # matcing the vowels
    print([w for w in lst if re.search(r'^p', w)]) # matcing the word starting with 'p'
    print([w for w in lst if re.search(r'^t[aeiou]', w)]) # matcing the word starting 't' then followed by any vowel
    print([w for w in lst if re.search(r'.[^aeiou].', w)]) # matcing the word not having a vowel

    print (re.findall(r'[g-z]', str)) # matching single character in the range

    word = re.search(r'python', str) #
    print(word.start()) # the starting index of the found pattern 
    print(word.end()) # end index of the found pattern

    # finding metacharacter, e.g., '.'
    dot = re.search(r'\.', str) ## use escape character '\' to match any special character e.g., '.'
    print(dot)
    dot = re.search(r'.', str) # without '\' the pattern will match the first character i.e., 'H' in str
    print(dot)
    

    # search() vs match()
    # match() finds the pattern at the beginning of the input string
    # search() finds the patter anywhere in the input sting
    trySearch = re.search(r'python', str)
    if trySearch:
        print('found by search')
    else:
        print('NOT FOUND BY SEARCH')

    tryMatch = re.match(r'python', str)
    if tryMatch:
        print('found by match')
    else:
        print('NOT FOUND BY MATCH')


    sports = 'hockey, soccer, rugby, football, basketball, snowboarding'
    print(re.findall(r'[aeiou]{2}', sports)) # find all occurrences of double lower case vowels

    str = 'We are from Earth.'
    print(bool(re.search(r'\Awe', str, flags=re.I)))



