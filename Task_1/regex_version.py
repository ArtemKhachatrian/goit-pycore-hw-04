import time
from pathlib import Path
import re
path = Path("text.txt")

def total_salary(path):
    member_counter = 0
    total = 0
    with open("text.txt", "r") as fh:
        d1 = time.time()
        line = fh.read()
        line = re.findall(r"\d+",line)
        for i in line:
            line_int = int(i)
            total += line_int
            member_counter+=1
    av_sum = total // member_counter
    my_tuple = (av_sum, total)
    d2 =time.time()

    print(d2 - d1)
    return my_tuple

print(total_salary(path))