from phonetics import sounds

with open('example_words.txt') as f:
	for line in f:
		word, *examples = line.split()
		print(word, end=' ')
		for example in examples:
			print(f"{example}[{' '.join(sounds(example))}]", end=' ')
		print()