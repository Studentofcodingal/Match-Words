def match_words(words):
    ctr = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            lst.append(word)
    print("List of words with first and last characters same\n", lst)
    return ctr
count = match_words(['Hello', 'Hi', 'malayalam', '1222222233333331', 'tfguytghjuytghuytghytfvbhytgbhytfvbytfvhytrfvgtrfvgtrfdcvgtrfgtrt'])
print("Number of words which have the first and last letters same are : - ", count)
