from tkinter import filedialog
import time
import joblib
import pandas as pd
from keras.models import Sequential
from keras.layers import Dense,LSTM
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import numpy






class makingModel:



    def __init__(self, algorithm,data, target,epochsEntry,batchSizeEntry,nEstimatorsEntry,resultBox,targetValuesData):#,train_page):#,selectedColumns):

         self.algorithm=algorithm
         self.data =data
         self.target=target
         self.resultBox=resultBox
         self.targetValuesData=targetValuesData


         self.epochsEntry=epochsEntry
         self.batchSizeEntry=batchSizeEntry
         self.nEstimatorsEntry=nEstimatorsEntry


         try:

           self.valueCount = len(pd.unique(self.data[[self.target]].values.ravel()))

         except Exception as e:

             print(e)

         if self.valueCount == 2:
            self.lossCategory = 'binary_crossentropy'
            self.valueCount=self.valueCount-1

         else:
            self.lossCategory = 'sparse_categorical_crossentropy'


         self.secondNeuronNum = len(data.columns)- 1
         self.firstNeuronNum = round(1.5 * self.secondNeuronNum)

         self.Y = self.data[self.target].values
         self.X = self.data.drop(self.target, axis=1).values
         seed = 7
         numpy.random.seed(seed)
         self.x_train, self.x_test, self.y_train, self.y_test = train_test_split(self.X, self.Y, test_size=0.20, random_state=seed)




    def makeModel(self):

        # variables
        accuracy=''
        startTime = time.time()

        try:

            if (self.algorithm== 'RNN LSTM'):

                # define the keras model
                model = Sequential()
                model.add(LSTM(self.firstNeuronNum, input_shape=(self.secondNeuronNum, 1), return_sequences=True))
                model.add(LSTM(self.secondNeuronNum))
                model.add(Dense(self.valueCount, activation='softmax'))

                # compile the keras model
                model.compile(loss=self.lossCategory, optimizer='adam', metrics=['accuracy'])

                # fit the keras model on the dataset
                model.fit(self.x_train, self.y_train, epochs=int(self.epochsEntry.get()), batch_size=int(self.batchSizeEntry.get()))

                # evaluate the keras model
                _,accuracy = model.evaluate(self.x_test,self.y_test)

                # saving in selected place
                path = filedialog.askdirectory(initialdir="C:/", title="Select path")
                modelPath = path + "/rnn_lstm_model.sav"

                joblib.dump(model,modelPath)

                csvPath = path + "/Target_Values.csv"
                self.targetValuesData.to_csv(csvPath, index=False, header=False)



            elif (self.algorithm == 'Random Forest'):

                # Split training set and test set
                train_X, test_X, train_Y, test_Y = train_test_split(self.X, self.Y, test_size=0.2, random_state=0)
                selectedColumnLength = round((len(self.data.columns) - 1) / 2)
                print(selectedColumnLength)

                model = RandomForestClassifier(n_estimators=int(self.nEstimatorsEntry.get()), criterion="entropy",
                                             min_samples_leaf=2, max_depth=25,
                                             max_features=selectedColumnLength, n_jobs=-1, warm_start=True)

                # Training
                model.fit(train_X, train_Y)

                # Forecast and evaluate
                predict_Y = model.predict(test_X)

                # saving in selected place
                path = filedialog.askdirectory(initialdir="C:/", title="Select path")
                modelPath = path + "/randomForest_model.sav"

                joblib.dump(model,modelPath)

                csvPath=path + "/Target_Values.csv"
                self.targetValuesData.to_csv(csvPath, index=False, header=False)

                accuracy=accuracy_score(y_pred=predict_Y, y_true=test_Y)


            elif (self.algorithm == 'Dense Deep Learning'):

                # define the keras model
                model = Sequential()
                print("first neuron",self.firstNeuronNum )
                print("second neuron", self.secondNeuronNum)
                model.add(Dense(self.firstNeuronNum, input_dim=self.secondNeuronNum, activation='relu'))
                model.add(Dense(self.secondNeuronNum, activation='relu'))
                print("value count", self.valueCount)
                model.add(Dense(self.valueCount, activation='softmax'))

                print("loss category", self.lossCategory)
                # compile the keras model
                model.compile(loss=self.lossCategory, optimizer='adam', metrics=['accuracy'])

                # fit the keras model on the dataset
                model.fit(self.x_train, self.y_train, epochs=int(self.epochsEntry.get()),
                          batch_size=int(self.batchSizeEntry.get()))


                # evaluate the keras model
                _, accuracy = model.evaluate(self.x_test, self.y_test)

                # saving in selected place
                path = filedialog.askdirectory(initialdir="C:/", title="Select path")
                modelPath=path + "/dense_deep_learning_model.sav"

                joblib.dump(model,modelPath)

                csvPath = path + "/Target_Values.csv"
                self.targetValuesData.to_csv(csvPath, index=False, header=False)


            # end time
            endTime=time.time()

            self.resultBox.insert('end', f"Accuracy: {accuracy * 100}\n")
            self.resultBox.insert('end', f"Runtime of the program is {endTime-startTime}\n")
            self.resultBox.place(x=50, y=125)




        except Exception as e:


            self.resultBox.insert('end',e)
            self.resultBox.place(x=50, y=125)
            print(e)












