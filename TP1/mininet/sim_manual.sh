#!/bin/bash

cd mininet

sudo rm -rf storage

mkdir storage

cd storage

mkdir client

mkdir server

cd ..

sudo python3 demo_manual.py $PROTOCOL

sudo rm -r storage

cd ..