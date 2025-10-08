def get_word_count(book):
    words = book.split()
    return len(words)

def count_chars(book):
    count_dict = {}
    for char in book.lower():
        if char not in count_dict:
            count_dict[char] = 1
        else:
            count_dict[char] += 1
    return count_dict

def sort_chars(chars):
    sorted_chars = []
    for k, v in chars.items():
        if k.isalpha():
            sorted_chars.append({"char": k, "num": v})

    def get_num(d):
        return d["num"]

    sorted_chars.sort(key=get_num, reverse=True)
    return sorted_chars
