from stats import get_word_count,count_chars,sort_chars
import sys
def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    #print(file_contents)
    return file_contents

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    book = get_book_text(sys.argv[1])
    num_words = get_word_count(book)
    chars = count_chars(book)
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    sorted_chars = sort_chars(chars)
    #print(f"{sorted_chars}")
    for item in sorted_chars:
        print(f"{item["char"]}: {item["num"]}")

main()
