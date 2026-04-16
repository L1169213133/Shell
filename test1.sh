#!/bin/bash
# 九九乘法表
for ((i=1; i<=9; i++))
do
    for ((j=1; j<=i; j++))
    do
        s=$((i * j))
        echo -ne "$i*$j=$s\t"
    done
    echo
done
