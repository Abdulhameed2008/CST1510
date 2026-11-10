"""
RECORD CHECK  -  my version
===========================

Name  :  Abdul Hameed
Lane  :  AI
Date  :  10/11/2026

Run it:   python template.py

Work through the numbered sections in order. Each one tells you what it must do.
Delete these instructions as you replace them with your code.
"""

def parse_line(raw_line):
    """Converts messy raw data into clean dictionary"""
    new = raw_line.strip()
    survey_part,rest = new.split(",",1)
    survey = survey_part.strip().lower()

    dict = {"Survey":survey}
    for piece in rest.split(","):
        label,value = piece.split("=")
        dict[label.strip().lower()]=float(value.strip())
    return dict

def status_of(rating, age, min_age=18):
    """Returns FLAGGED if rating or age looks invalid, else OK"""
    if rating < 1 or rating > 5:
        return "FLAGGED"
    elif age < min_age or age > 100:
        return "FLAGGED"
    else:
        return "OK"

with open("raw_records","w") as f:
    f.write("  Survey_2026 , rating=4 , age=23  \n")
    f.write("  Survey_2019 , rating=3 , age=12  \n")
    f.write("  Survey_2025 , rating=2 , age=18  \n")
    f.write("  Survey_2020 , rating=5 , age=9  \n")
    f.write("  Survey_2021 , rating=9 , age=25  \n")
    f.write("  Survey_2018 , rating=1 , age=unknown  \n")



count=0
total=0
with open("raw_records") as f:
    for raw_record in f:
        try:
            data = parse_line(raw_record)
            status = status_of(data["rating"],data["age"])
            print(data,status)
            if status=="FLAGGED":
                count+=1
        except ValueError:
            print("Could not parse:",raw_record)
        total+=1
print()
print(f"Total records: {total}, Total Flagged: {count}")


