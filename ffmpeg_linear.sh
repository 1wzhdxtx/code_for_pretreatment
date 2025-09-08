#!/bin/bash

if [ ! -f "$1" ]; then
    echo "错误：输入文件 $1 不存在"
    exit 1
fi

# 指定 FFmpeg 路径
FFMPEG="/usr/local/bin/ffmpeg"

# 第一步：测量音频参数
echo "正在测量音频参数..."
# 使用更可靠的方式捕获 JSON 数据
json_output=$($FFMPEG -i "$1" -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | awk '/{/,/}/')

# 检查是否成功获取JSON数据
if [ -z "$json_output" ]; then
    echo "错误：无法获取音频测量数据"
    echo "尝试调试命令:"
    $FFMPEG -i "$1" -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -f null -
    exit 1
fi

# 从JSON中提取所需参数
measured_I=$(echo "$json_output" | jq -r '.input_i')
measured_TP=$(echo "$json_output" | jq -r '.input_tp')
measured_LRA=$(echo "$json_output" | jq -r '.input_lra')
measured_thresh=$(echo "$json_output" | jq -r '.input_thresh')
offset=$(echo "$json_output" | jq -r '.target_offset')

# 检查参数是否有效
if [ -z "$measured_I" ] || [ -z "$measured_TP" ] || [ -z "$measured_LRA" ] || [ -z "$measured_thresh" ] || [ -z "$offset" ]; then
    echo "错误：无法解析音频参数"
    echo "原始JSON输出："
    echo "$json_output"
    exit 1
fi

# 第二步：应用标准化处理
output_file="${1%.*}_linear.wav"
echo "正在应用响度标准化..."
echo "使用参数:"
echo "  measured_I=$measured_I"
echo "  measured_TP=$measured_TP"
echo "  measured_LRA=$measured_LRA"
echo "  measured_thresh=$measured_thresh"
echo "  offset=$offset"

$FFMPEG -i "$1" -af "loudnorm=I=-16:measured_I=$measured_I:measured_TP=$measured_TP:measured_LRA=$measured_LRA:measured_thresh=$measured_thresh:offset=$offset:print_format=summary" "$output_file"

echo "处理完成！输出文件: $output_file"