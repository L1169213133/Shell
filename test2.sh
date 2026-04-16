#!/bin/bash
# 判断目录中具有读权限的文件
echo "请输入一个目录路径："
read dire

if [ -d "$dire" ]; then
    file=`ls $dire`
    for filename in $file
    do
        if [ -r "$dire/$filename" ]; then
            echo "$filename can be read"
            ls -l "$dire/$filename"
        fi
    done
else
    echo "错误：'$dire' 不是一个有效的目录！"
fi
