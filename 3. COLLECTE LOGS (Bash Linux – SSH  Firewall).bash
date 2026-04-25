#!/bin/bash

LOG_FILE="/var/log/auth.log"
OUTPUT="ssh_logs.txt"

grep "Failed password" $LOG_FILE > $OUTPUT

echo "[INFO] Logs SSH extraits"
