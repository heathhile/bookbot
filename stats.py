def get_word_count(file):
    words = file.split()
    return len(words)

def get_char_count(text):
    chars = {}
    for ch in text.lower():
        if ch.isalpha():
            if ch in chars:
                chars[ch] += 1
            else:
                chars[ch] = 1
    return chars

def get_sorted_list(counts):
    entries = []
    for char, num in counts.items():
        entries.append({"char": char, "num": num})

    def sort_key(item):
        return (-item["num"], item["char"])

    entries.sort(key=sort_key)
    return entries

