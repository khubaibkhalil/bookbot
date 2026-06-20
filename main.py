from stats import get_book_text, get_book_words , number_of_times , chars_dict_to_sorted_list
import sys

if(len(sys.argv)!=2):
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)



def main():
    filepath= sys.argv[1]
    words = get_book_words(filepath)
    result  = number_of_times(filepath)
    print_report(filepath, words ,chars_dict_to_sorted_list(result) )

def print_report(path, count, sortedlist):
    print("============ BOOKBOT ============")
    print("Analyzing book found at" ,path, "...")
    print("----------- Word Count ----------")
    print("Found",len(get_book_words(path)),"total words")
    print("--------- Character Count -------")
    for c in sortedlist:
        if(c[0].isalpha()):
            print(f"{c[0]}: {c[1]}")


main()
