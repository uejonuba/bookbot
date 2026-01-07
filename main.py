def get_book_text(file_path):
    my_file = ""
    with open(file_path) as f:
        my_file = f.read()
    return my_file
    
def count_words(book_string):
    str_array = book_string.split()
    return len(str_array)

def main():
    my_book = get_book_text("books/frankenstein.txt")
    print(f"Found {count_words(my_book)} total words")
    ##print(my_book)
main()
