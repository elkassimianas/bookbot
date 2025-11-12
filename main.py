import sys
from stats import get_num_words, get_num_characters, get_sorted_list_dictionaries

def get_book_text(filepath):
	file_contents = ""
	with open(filepath) as f:
		file_contents = f.read()
	return file_contents

def main():
	if len(sys.argv) == 1:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
	filepath = sys.argv[1]
	print("============ BOOKBOT ============")
	print(f"Analyzing book found at {filepath}...")
	book_text = get_book_text(filepath)
	num_words = get_num_words(book_text)
	print("----------- Word Count ----------")
	print(f"Found {num_words} total words")
	num_characters = get_num_characters(book_text)
	num_characters = get_sorted_list_dictionaries(num_characters)
	print("--------- Character Count -------")
	for char_dict in num_characters:
		char_name = char_dict["char"]
		char_num = char_dict["num"]
		if char_name.isalpha():
			print(f"{char_name}: {char_num}")
	return

main()
