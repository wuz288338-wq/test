#!/bin/bash

if [ $# -ne 2 ]; then
    echo "用法: $0 <搜索文件> <搜索内容>"
    exit 1
fi

search_file="$1"
search_content="$2"
output_file="search_results_$(date +%Y%m%d_%H%M%S).txt"

# 检查文件是否存在
if [ ! -f "$search_file" ]; then
    echo "错误: 文件 '$search_file' 不存在"
    exit 1
fi

# 执行搜索并保存结果
echo "正在文件 '$search_file' 中搜索 '$search_content'..."
echo "搜索结果将保存到 '$output_file'"
echo "===================================="

# 使用grep搜索并显示行号
grep -n "$search_content" "$search_file" | tee "$output_file"

# 检查是否有结果
if [ ! -s "$output_file" ]; then
    echo "未找到匹配内容"
    rm "$output_file"
else
    echo "===================================="
    echo "搜索完成，结果已保存到 '$output_file'"
    echo "共找到 $(wc -l < "$output_file") 处匹配"
fi
