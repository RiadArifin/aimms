from sklearn.preprocessing import LabelEncoder, StandardScaler
from numpy import set_printoptions
import pandas as pd
from sklearn import preprocessing

class preProcess:


    def labelEncoding(data):

        headerList = list(data)

        data[headerList]= data[headerList].apply(LabelEncoder().fit_transform)

        return data

    def standardization(data):

        array = data.values
        data_scaler = StandardScaler().fit(array)
        data_rescaled = data_scaler.transform(array)
        set_printoptions(precision=2)
        #print("\nRescaled data:\n", data_rescaled[0:columnLength])

        df = pd.DataFrame(array, columns=list(data))
        #print(df)

        return df

    def scaling(data):

        array = data.values
        data_scaler = preprocessing.MinMaxScaler(feature_range=(0, 1))
        data_rescaled = data_scaler.fit_transform(array)
        set_printoptions(precision=1)
        #print("\nScaled data:\n", data_rescaled[0:columnLength])

        df = pd.DataFrame(array, columns=list(data))
        #print(df)

        return df
