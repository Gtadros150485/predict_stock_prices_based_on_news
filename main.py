import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.ensemble import RandomForestClassifier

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

for index in new_index:
    data_frame[index] = data_frame[index].str.lower()

head_lines_list = []
for row in range(0, len(data_frame.index)):
    head_lines_list.append(" ".join(str(x) for x in data_frame.iloc[row,0:25]))


count_Vectorizer = CountVectorizer(ngram_range=(2,2))

traindataset = count_Vectorizer.fit_transform(head_lines_list)

randomclassifier = RandomForestClassifier()
randomclassifier.fit(traindataset,traindataset['Label'])
RandomForestClassifier(n_estimators=100)



