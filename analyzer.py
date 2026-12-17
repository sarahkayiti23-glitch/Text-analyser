print("===== TEXT ANALYZER =====")
text = input("Enter a text: ")
print("Your text is: ")
print(text)

words = text.split()
word_count = len(words)
print("\n--- BASIC STATISTICS ---")
print("The total number of words : ", word_count)

#count the characters including the spaces
character_count = len(text)
print("Total characters : ", character_count)

#count the characters excluding the spaces
characters_without_spaces =len(text.replace(" ",""))
print("Characters without spaces : ", characters_without_spaces)

#count vowels and consonants
vowels = "aeiou"
vowel_count = 0
consonant_count = 0
for letter in text.lower():
    if letter in vowels:
        vowel_count += 1
    elif letter.isalpha():
        consonant_count +=1

print("\n--- LETTER ANALYSIS ---")
print("Vowels: ", vowel_count)
print("Consonants: ", consonant_count)

#find the most frequent words 
print("\n--- WORD FREQUENCY ---")
# step1: clean the punctuations
text_clean = text.lower()
punctuation = ".,!?;:()«»\""
for symbol in punctuation:
    text_clean = text_clean.replace(symbol,"")

words = text_clean.split()

# step2: logic
word_frequency = {}
for word in words:
    if word in word_frequency:
        word_frequency[word] += 1
    else:
        word_frequency[word] = 1
for word,frequency in word_frequency.items():
    print(word, ":", frequency)

#Average word length 
print("\n ---Average word length---")
total_letters = 0
for word in words: 
    total_letters += len(word)

if len(words) > 0:
    average = total_letters/ len(words)
    print("\nAverage word length:", round(average, 2))


print("\n===== ANALYSIS COMPLETE =====")
