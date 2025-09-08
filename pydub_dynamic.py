from pydub import AudioSegment, effects
audio = AudioSegment.from_file("/data/workspace/new_test/test0005.wav")
normalized = effects.normalize(audio)
normalized.export("pydub_test0005.wav", format="wav")