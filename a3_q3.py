def count_vowels(s):
    vowels = "aeiouAEIOU"
    return sum(1 for ch in s if ch in vowels)

def count_consonants(s):
    vowels = "aeiouAEIOU"
    return sum(1 for ch in s if ch.isalpha() and ch not in vowels)

def vowel_consonant_ratio(v, c):
    if c == 0:
        return "Undefined (No consonants)"
    return v / c

string = input("Enter a string: ")

v = count_vowels(string)
c = count_consonants(string)

print("Vowels:", v)
print("Consonants:", c)
print("Vowel to Consonant Ratio:", vowel_consonant_ratio(v, c))
