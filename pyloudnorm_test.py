import soundfile as sf
import pyloudnorm as pyln
from pyloudnorm import IIRfilter

# 1. 加载音频文件
data, rate = sf.read("/data/workspace/new_test/uppest_test0005.wav")

# 2. 创建不同块大小的响度计
meter1 = pyln.Meter(rate)                               # 400ms块大小
meter2 = pyln.Meter(rate, block_size=0.200)             # 200ms块大小

# 3. 创建不同滤波器配置的响度计
meter3 = pyln.Meter(rate)                               # BS.1770标准
meter4 = pyln.Meter(rate, filter_class="DeMan")         # DeMan滤波器
meter5 = pyln.Meter(rate, filter_class="Fenton/Lee 1")  # Fenton/Lee 1
meter6 = pyln.Meter(rate, filter_class="Fenton/Lee 2")  # Fenton/Lee 2
meter7 = pyln.Meter(rate, filter_class="Dash et al.")   # Dash et al.

# 4. 创建自定义滤波器
my_high_pass = IIRfilter(0.0, 0.5, 20.0, rate, 'high_pass')
my_high_shelf = IIRfilter(2.0, 0.7, 1525.0, rate, 'high_shelf')

# 5. 创建自定义响度计
meter8 = pyln.Meter(rate, filter_class="custom")
meter8._filters = {'my_high_pass': my_high_pass, 'my_high_shelf': my_high_shelf}

# 6. 测量综合响度（使用所有响度计）
loudness1 = meter1.integrated_loudness(data)
loudness2 = meter2.integrated_loudness(data)
loudness3 = meter3.integrated_loudness(data)
loudness4 = meter4.integrated_loudness(data)
loudness5 = meter5.integrated_loudness(data)
loudness6 = meter6.integrated_loudness(data)
loudness7 = meter7.integrated_loudness(data)
loudness8 = meter8.integrated_loudness(data)

# 7. 测量响度范围（LRA）
lra1 = meter1.loudness_range(data)
lra2 = meter2.loudness_range(data)
lra3 = meter3.loudness_range(data)
lra4 = meter4.loudness_range(data)
lra5 = meter5.loudness_range(data)
lra6 = meter6.loudness_range(data)
lra7 = meter7.loudness_range(data)
lra8 = meter8.loudness_range(data)

# 8. 使用 normalize.peak 进行峰值归一化（仅用于演示）
peak_normalized1 = pyln.normalize.peak(data, -1.0)
peak_normalized2 = pyln.normalize.peak(data, -1.0)
peak_normalized3 = pyln.normalize.peak(data, -1.0)
peak_normalized4 = pyln.normalize.peak(data, -1.0)
peak_normalized5 = pyln.normalize.peak(data, -1.0)
peak_normalized6 = pyln.normalize.peak(data, -1.0)
peak_normalized7 = pyln.normalize.peak(data, -1.0)
peak_normalized8 = pyln.normalize.peak(data, -1.0)

# 9. 打印结果
print("===== 音频分析结果 =====")
print(f"采样率: {rate} Hz")
print("\n===== 不同配置的综合响度 =====")
print(f"400ms块大小: {loudness1:.2f} LUFS")
print(f"200ms块大小: {loudness2:.2f} LUFS")
print(f"BS.1770标准: {loudness3:.2f} LUFS")
print(f"DeMan滤波器: {loudness4:.2f} LUFS")
print(f"Fenton/Lee 1: {loudness5:.2f} LUFS")
print(f"Fenton/Lee 2: {loudness6:.2f} LUFS")
print(f"Dash et al.: {loudness7:.2f} LUFS")
print(f"自定义滤波器: {loudness8:.2f} LUFS")
print("\n===== 不同配置的响度范围 =====")
print(f"400ms块大小: {lra1:.2f} LU")
print(f"200ms块大小: {lra2:.2f} LU")
print(f"BS.1770标准: {lra3:.2f} LU")
print(f"DeMan滤波器: {lra4:.2f} LU")
print(f"Fenton/Lee 1: {lra5:.2f} LU")
print(f"Fenton/Lee 2: {lra6:.2f} LU")
print(f"Dash et al.: {lra7:.2f} LU")
print(f"自定义滤波器: {lra8:.2f} LU")
print("\n===== 峰值归一化完成 =====")
print("所有配置的音频均已峰值归一化到 -1 dB")
print("=========================")