from pathlib import Path


path = Path("cats_info.txt")

def get_cats_info(path : Path)->list:
    cats_list = []
    try:
        with open(path,encoding="utf-8") as fh:
            for line in fh:
                cat_id,name,age = line.strip().split(",")
                cat = {
                    "id":cat_id,
                    "name":name,
                    "age":int(age)
                }
                cats_list.append(cat)
        return cats_list
    except (FileNotFoundError,UnicodeDecodeError):
        print("File not found or was corrupted")



print(get_cats_info(path))