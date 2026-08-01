import time
from pathlib import Path

path = Path("text.txt")
#Just for fun uncomment lines 12,19,20, check time, run regex_version and compare - regex is !@#$

def total_salary(path: Path) -> tuple[int,int] | None:
    member_counter = 0
    total = 0
    try:
        with open(path,encoding="utf-8") as fh:
            #d1 = time.time()
            for line in fh:
                line = line.split(",")
                line = int(line[1])
                total += line
                member_counter +=1
        av_sum = total // member_counter
        #d2 = time.time()
        #print(d2 - d1)
        return av_sum, total
    except (FileNotFoundError, UnicodeDecodeError):
         print("File not found or was corrupted")


print(total_salary(path))
