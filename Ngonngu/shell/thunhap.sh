#!/bin/bash
FILE="$HOME/tensv_masv/dulieu/nhanvien.csv"

if [ ! -f "$FILE" ]; then
    echo "Khong tim thay file $FILE"
    exit 1
fi

awk -F',' 'NR==1 {print $1 ",Tong thu nhap"}
NR>1 {
    tong = $3 + $4
    print $1 ": " tong
}' "$FILE"
