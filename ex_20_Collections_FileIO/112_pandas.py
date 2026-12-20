import pandas as pd
import os

base_dir= os.path.dirname(os.path.abspath(__file__))
filePath= os.path.join(base_dir,'td.csv')

dr= pd.read_csv(filePath)
print(dr)