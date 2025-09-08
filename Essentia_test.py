import essentia.standard as es
import numpy as np

def essentia_rms(file_path, frame_size=2048, hop_size=1024):
    audio = es.MonoLoader(filename=file_path)()
    frame_cutter = es.FrameCutter(frameSize=frame_size, hopSize=hop_size, startFromZero=True)
    rms_calc = es.RMS()
    rms_list = []

    while True:
        frame = frame_cutter(audio)
        if frame is None or len(frame) == 0:
            break
        rms_list.append(rms_calc(frame))

    max_rms=max(rms_list)
    min_rms=min(rms_list)

    return {
        'min_rms':min_rms,
        'max_rms':max_rms
    }

# 使用示例
rms_essentia = essentia_rms('/data/workspace/new_test/IC0936W0001.wav')
print(rms_essentia)