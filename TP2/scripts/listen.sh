#!/bin/bash
# Usage: ./listen.sh <protocol> <port>
# <protocol>: tcp or udp
# <port>: Port to listen on
# Example: ./listen.sh tcp 5001

if [ "$#" -ne 2 ]; then
    echo "Usage: $0 <protocol> <port>"
    echo "Example: $0 tcp 5001"
    exit 1
fi

PROTOCOL=$1
PORT=$2

if [ "$PROTOCOL" = "tcp" ]; then
    iperf -s -p "$PORT"
elif [ "$PROTOCOL" = "udp" ]; then
    iperf -s -u -p "$PORT"
else
    echo "Invalid protocol. Use 'tcp' or 'udp'."
    exit 1
fi
