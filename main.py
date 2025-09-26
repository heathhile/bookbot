import sys
from stats import get_word_count, get_char_count, get_sorted_list

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    filepath = sys.argv[1]
    text = get_book_text(filepath)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    num_words = get_word_count(text)
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    count_chars = get_char_count(text)
    char_list = get_sorted_list(count_chars)
    for item in char_list:
        print(f"{item['char']}: {item['num']}")
    print("============= END ===============")
if __name__ == '__main__':
    main()
