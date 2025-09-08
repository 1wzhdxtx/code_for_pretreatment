import pyloudnorm as pyln
import soundfile as sf

# 输入输出文件
input_file = "/data/workspace/new_test/test0005.wav"
output_file = "pyln_test0005.wav"

# 读取音频后返回 numpy 数组和采样率
data, rate = sf.read(input_file)

# 建立响度计（ITU-R BS.1770 / EBU R128）
meter = pyln.Meter(rate)

# 测量原始响度
loudness = meter.integrated_loudness(data)
print(f"原始响度: {loudness:.2f} LUFS")

# 目标响度，可以进行调节
target_loudness = -20.0

# 自动归一化
normalized_audio = pyln.normalize.loudness(data, loudness, target_loudness)

# 保存结果
sf.write(output_file, normalized_audio, rate)
print(f"处理完成！输出文件: {output_file}")