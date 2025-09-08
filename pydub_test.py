from pydub import AudioSegment
import numpy as np

def pydub_rms(file_path, frame_size=2048, hop_size=1024):
    audio = AudioSegment.from_file(file_path)
    samples = np.array(audio.get_array_of_samples(), dtype=np.float32)

    if audio.channels > 1:
        samples = samples[::audio.channels]  # 取左声道

    # 归一化到 [-1,1]
    samples /= 32768.0

    rms_list = []
    for start in range(0, len(samples) - frame_size + 1, hop_size):
        frame = samples[start:start+frame_size]
        rms_list.append(np.sqrt(np.mean(frame**2)))

    max_rms=max(rms_list)
    min_rms=min(rms_list)

    return {
        'min_rms':min_rms,
        'max_rms':max_rms
    }

# 使用示例
rms_pydub = pydub_rms('/data/workspace/new_test/IC0936W0001.wav')
print(rms_pydub)