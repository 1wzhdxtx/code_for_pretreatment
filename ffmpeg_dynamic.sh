#!/bin/bash

# 用法: bash <文件名称>.sh input.wav output.wav

if [ $# -lt 2 ]; then
    echo "用法: $0 输入文件 输出文件"
    exit 1
fi

infile="$1"
outfile="$2"

if [ ! -f "$infile" ]; then
    echo "错误: 输入文件 $infile 不存在"
    exit 1
fi

echo "正在使用 dynaudnorm 进行自动增益..."
ffmpeg -y -i "$infile" \
    -af "dynaudnorm=f=150:p=0.9:m=10:s=10:b=true:n=true:c=0.5" \
    -ar 16000 -ac 1 \
    "$outfile"

echo "完成！输出文件: $outfile"