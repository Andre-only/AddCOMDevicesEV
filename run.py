#!/usr/bin/env python
# -*- coding:utf-8 -*-
import os
import time
import sys
# import serial

files = ["AddDevicesMoreTest.py"]
# # while True:
# #     for m in range(0, 20000):
for i in range(50000):
    print("AddDevicesMoreTest ," + str(i))
    for f in files:
        print(os.system("python " + f))
    if i > 0:
        time.sleep(120)

# a=[[0,1],[2,3],[4,5]]
# for i in reversed(a):
#     print(i)
