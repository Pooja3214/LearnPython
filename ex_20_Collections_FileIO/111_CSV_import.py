import csv
import os

base_dir= os.path.dirname(os.path.abspath(__file__))
filePath= os.path.join(base_dir,'td.csv')

with open(filePath) as csvfile:
    reader= csv.reader(csvfile)
    next(reader)

    for col in reader:
        print(col[0], col[1], sep="|")