import torchaudio
import torch
import numpy as np

def torchaudio_rms(file_path, frame_size=2048, hop_size=1024):
    waveform, sr = torchaudio.load(file_path)
    waveform = waveform[0]  # 单声道
    rms_list = []

    for start in range(0, len(waveform) - frame_size + 1, hop_size):
        frame = waveform[start:start+frame_size]
        rms_list.append(torch.sqrt(torch.mean(frame**2)).item())
    max_rms=max(rms_list)
    min_rms=min(rms_list)

    return {
        'min_rms':min_rms,
        'max_rms':max_rms
    }

# 使用示例
rms_torchaudio = torchaudio_rms('/data/workspace/new_test/IC0936W0001.wav')
print(rms_torchaudio)