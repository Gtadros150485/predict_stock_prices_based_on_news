import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data_frame = pd.read_csv('Data.csv', encoding='ISO-8859-1')

#filtering
train = data_frame[data_frame['Date']<'20150101']
test = data_frame[data_frame['Date']>'20141231']

data_frame = train.iloc[:,2:27]
data_frame.replace("[^a-zA-Z]", " ", regex=True, inplace=True)

list1 = [i for i in range(25)]
new_index = [str(i) for i in list1]
data_frame.columns = new_index
data_frame.head(5)


