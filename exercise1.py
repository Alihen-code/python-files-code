text = "the cat the dog the cat"

def word_counts(text):
    words = text.lower().split()
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts          
    

print(word_counts(text))