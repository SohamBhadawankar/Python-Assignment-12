def ChkVowel():
    ch = input("Enter a character: ")

    if ch in ('a', 'e', 'i', 'o', 'u'):
        print("Vowel")
    else:
        print("Consonant")

ChkVowel()