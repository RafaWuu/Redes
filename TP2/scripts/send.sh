#!/bin/bash
# Usage: ./send.sh <protocol> <address> <port> [sender_port]
# <protocol>: tcp or udp
# <address>: Target IP or hostname
# <port>: Target port
# [sender_port]: Optional. The sender's port. If not specified, the OS will choose.

if [ "$#" -lt 3 ] || [ "$#" -gt 4 ]; then
    echo "Usage: $0 <protocol> <address> <port> [sender_port]"
    exit 1
fi

PROTOCOL=$1
ADDRESS=$2
PORT=$3
SENDER_PORT=$4

if [ "$PROTOCOL" = "tcp" ]; then
    if [ -z "$SENDER_PORT" ]; then
        iperf -c "$ADDRESS" -p "$PORT" -t 1 -b 1M
    else
        iperf -c "$ADDRESS" -p "$PORT" -B "$SENDER_PORT" -t 1 -b 1M
    fi
elif [ "$PROTOCOL" = "udp" ]; then
    if [ -z "$SENDER_PORT" ]; then
        iperf -c "$ADDRESS" -p "$PORT" -u -b 1M -t 1
    else
        iperf -c "$ADDRESS" -p "$PORT" -u -b 1M -B "$SENDER_PORT" -t 1
    fi
else
    echo "Invalid protocol. Use 'tcp' or 'udp'."
    exit 1
fi
