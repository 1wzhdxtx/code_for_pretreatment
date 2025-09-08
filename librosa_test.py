import librosa
import numpy as np

def librosa_rms(file_path, frame_size=2048, hop_size=1024):
    y, sr = librosa.load(file_path, sr=None)
    rms = librosa.feature.rms(y=y, frame_length=frame_size, hop_length=hop_size)[0]
    max_rms=max(rms)
    min_rms=min(rms)

    return {
        'min_rms':min_rms,
        'max_rms':max_rms
    }

# 使用示例
rms_librosa = librosa_rms('/data/workspace/new_test/IC0936W0001.wav')
print(rms_librosa)