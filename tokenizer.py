# Simple Word Tokenization Algorithm

def tokenize(text):
    # Convert to lowercase
    text = text.lower()
    
    # Remove punctuation manually
    punctuations = ".,!?;:'\"()[]{}"
    for p in punctuations:
        text = text.replace(p, "")
    
    # Split by spaces
    tokens = text.split()
    return tokens


# Input from user
text = input("Enter a sentence: ")

tokens = tokenize(text)

print("\nTokens:")
for token in tokens:
    print(token)