from pathlib import Path
from phonetics import ipa
from pydub import AudioSegment

SOUNDS = Path("sounds")

def speak(text):
    result = AudioSegment.empty()

    for char in ipa(text).replace(" ", ""):
        path = SOUNDS / f"{char}.mp3"
        result += AudioSegment.from_mp3(path)

    return result


text = input("> ")
speak(text).export("output.mp3", format="mp3")