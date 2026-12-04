import pandas as pd

chunk_size = 10000

for chunk in pd.read_csv("E:\\MCS_0058_Sohel_Core_Python\\programs\\archive\\IMDB Dataset.csv", chunksize = chunk_size):
    print(chunk.shape)