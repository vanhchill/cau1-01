#!/bin/bash
FILE="$HOME/ten_masv_that/data/khoahoc2.csv"
count=$(awk -F',' 'NR>1 && ($4+0) > 1000000 {c++} END {print c+0}' "$FILE")
echo "So khoa hoc co hoc phi > 1.000.000 VND: $count"
