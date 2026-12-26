import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ramen.jpg")
DST = "/output/entry.png"
os.makedirs(os.path.dirname(DST), exist_ok=True)
shutil.copyfile(SRC, DST)
