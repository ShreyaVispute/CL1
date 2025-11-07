import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download('stopwords')
nltk.download('punkt')

# Read file
with open('file.txt', 'r', encoding='utf8') as file:
    lines = file.readlines()

# Preprocessing and building inverted index
stop_words = set(stopwords.words('english'))
inverted_index = {}

for line_no, line in enumerate(lines, start=1):
    # Remove punctuation
    for p in '''!()-[]{};:'"\\,<>./?@#$%^&*_~''':
        line = line.replace(p, " ")

    # Lowercase + tokenize
    words = word_tokenize(line.lower())

    # Remove stopwords
    filtered_words = [w for w in words if w not in stop_words]

    # Build inverted index
    for word in filtered_words:
        if word not in inverted_index:
            inverted_index[word] = [line_no]
        else:
            # avoid duplicate entry for same line
            if line_no not in inverted_index[word]:
                inverted_index[word].append(line_no)

print("\nInverted Index: ")
for word, occurrences in inverted_index.items():
    print(f"{word}: {occurrences}")

# Search a word
search_word = 'text'
if search_word in inverted_index:
    print(f"\nThe word '{search_word}' is found in lines: {inverted_index[search_word]}")
else:
    print(f"\nThe word '{search_word}' is not found in the document.")
