import pickle
from pathlib import Path
import wave

def load_cmudict():
    if Path('cmudict.pkl').exists():
        with open('cmudict.pkl', 'rb') as pickle_file:
            return pickle.load(pickle_file)
    cmu = {}
    with open('cmudict', 'r', encoding='ISO-8859-1') as file:
        for line in file:
            word, *phonemes = line.split()
            if word[0].isalpha() and '(' not in word:
                cmu[word] = phonemes

    with open('cmudict.pkl', 'wb') as pickle_file:
        pickle.dump(cmu, pickle_file)
    return cmu
        

def sounds(text):
    cmudict = load_cmudict()
    first, *rest = text.split()
    sounds = []
    sounds.extend(cmudict[first.upper()])
    for word in rest:
        sounds.append('WORD_SEPARATOR')
        sounds.extend(cmudict[word.upper()])
    return sounds

def say(sounds, output='output.wav'):
    with wave.open(f'./sounds/{sounds[0]}.wav', 'rb') as first:
        params = first.getparams()

    with wave.open(output, 'wb') as output_file:
        output_file.setparams(params)
        for sound in sounds:
            with wave.open(f'./sounds/{sound}.wav', 'rb') as sound_file:
                output_file.writeframes(sound_file.readframes(sound_file.getnframes()))

say(sounds('i am batman'))