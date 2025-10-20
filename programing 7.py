

import re

def split_sentences(text):
    """Break the paragraph into separate sentences."""
    text = text.strip()
    parts = re.split(r'(?<=[.!?])\s+', text)
    sentences = [p for p in parts if p]
    return sentences

def show_results(sentences):
    """Display the sentences and total count."""
    print("\nSentences found:\n")
    for i, sentence in enumerate(sentences, start=1):
        print(f"{i}. {sentence}")
    print(f"\nNumber of sentences: {len(sentences)}")

def main():
    paragraph = input("Enter a paragraph: ")
    sentences = split_sentences(paragraph)
    show_results(sentences)

if __name__ == "__main__":
    main()
