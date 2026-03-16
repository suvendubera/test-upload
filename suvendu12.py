def remove_chars(word, n):
    print("original string :", word)
    res = word[n:]
    return res

print("Removing cherecters from a string")
print(remove_chars("pyantive", 4))
print(remove_chars("pynative", 2))