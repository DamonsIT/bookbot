def get_num_words(text):
    words = text.split()
    return len(words)

def get_char_counts(text):
    chars = {}
    for char in text.lower():
        if char in chars:
            chars[char] += 1
        else:
            chars[char] = 1
    return chars

def sort_char_counts(char_counts):
    # Convert dict → list of {"char": x, "num": y}
    sorted_list = []
    for char, count in char_counts.items():
        sorted_list.append({"char": char, "num": count})

    # Helper function for sorting
    def sort_key(item):
        return item["num"]

    # Sort descending
    sorted_list.sort(reverse=True, key=sort_key)

    return sorted_list
