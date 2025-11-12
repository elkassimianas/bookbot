def get_num_words(book):
	words = book.split()
	return len(words)

def get_num_characters(book):
	words = book.lower().split()
	count_chars = {}
	for word in words:
		for char in word:
			if char in count_chars:
				count_chars[char] = count_chars[char] + 1
			else:
				count_chars[char] = 1
	return count_chars

def sort_on(items):
	return items["num"]

def get_sorted_list_dictionaries(chars_dict):
	dicts_list = []
	for char in chars_dict:
		tmp_dict = {
			"char": char,
			"num": chars_dict[char]
		}
		dicts_list.append(tmp_dict)
	dicts_list.sort(reverse=True, key=sort_on)
	return dicts_list
