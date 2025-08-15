def search4vowels(word:str) ->set:
	vowels = set('aeiou')
	found = vowels.intersection(set(word))
	# for vowel in found:
	# 	print(vowel)

	return found

def search4letters(phrase:str, letters:str='aeiou') -> set:
	return set(letters).intersection(set(phrase))