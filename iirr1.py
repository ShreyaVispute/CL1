import nltk
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download('stopwords')
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('wordnet')

# Pre-processing Function
stopwords_list = stopwords.words('english')
lemma = WordNetLemmatizer()

def pre_processing(text):
    text = text.lower()
    words = word_tokenize(text)
    filtered_words = [word for word in words if word not in stopwords_list]
    lemmatized_words = [lemma.lemmatize(word) for word in filtered_words]
    return lemmatized_words

import fileinput
processed_text = []

file_name = "sample.txt"
with fileinput.input(files=file_name) as f:
    for line in f:
        line = line.strip()      # remove newline
        text = pre_processing(line)
        for i in text:
            processed_text.append(i)

print("Processed Words:", processed_text)

# Save to CSV
import csv
with open("output.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(processed_text)
