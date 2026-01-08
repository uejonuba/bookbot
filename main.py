from stats import *
import sys

def get_book_text(file_path):
    my_file = ""
    with open(file_path) as f:
        my_file = f.read()
    return my_file

def sort_on(items):
    return items["num"]

def dict_expand(my_dict):
    my_list = []
    for dpair in my_dict:
        my_list.append({"letter": dpair, "num": my_dict[dpair]})
    return my_list


def main():
    book_dir = ""
    if len(sys.argv) > 1 :
        book_dir = sys.argv[1]
    else :
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    my_book = get_book_text(book_dir)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_dir}...")
    print("----------- Word Count ----------")
    print(f"Found {get_num_words(my_book)} total words")
    print("--------- Character Count -------")
    chara_dict = get_num_chara(my_book)
    chara_list = dict_expand(chara_dict)
    chara_list.sort(reverse=True, key=sort_on)
    for pair in chara_list :
        if pair["letter"].isalpha() :
            print(f"{pair["letter"]}: {pair["num"]}")
    print("============= END ===============")    
    
    ##print(my_book)
main()
