def get_num_words(book_string):
    str_array = book_string.split()
    return len(str_array)

def get_num_chara(book_string):
    my_book = book_string.lower()
    my_dict = {}
    for letter in my_book:
        if letter in my_dict :
            my_dict[letter] = my_dict[letter] + 1
        else :
            my_dict[letter] = 1
    return my_dict
            
