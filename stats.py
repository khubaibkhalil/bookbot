def sort_on(count: tuple[str,int]):
    return count[1]

def chars_dict_to_sorted_list(chars:dict[str,int]):
    listt=[]
    for c in chars:
        count= chars[c]
        listt.append((c,count))

    sorted_list = sorted(listt, reverse=True, key=sort_on)
    return sorted_list

    

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
        return file_contents

def get_book_words(filepath):
    file_content = get_book_text(filepath)
    words = file_content.split()
    return words

def number_of_times(filepath):
        file_content = get_book_text(filepath)
        counts = {}
        for c in file_content.lower():
            if c in counts:
                counts[c] = counts[c] +1
            else:
                counts[c] = 1
        return counts
                
            
        
