from numpy import set_printoptions
from sklearn.feature_selection import SelectKBest,chi2
from sklearn import utils
import customtkinter as ct
import pandas as pd


# calling built in classes
from pre_process import preProcess
from model_maker import makingModel


class featureSelection:

    selectColumn = []

    def __init__(self,columnListBox,scoreTreeView,dataEncode,dataDropNaN,dataShuffle,dataStandardization,dataScaling,data
                 ,train_page,algorithm,targetColumn,numberOfColumnsEntry):

        # clean up pages in case new data or options are being
        for widgets in train_page.winfo_children():
            widgets.destroy()

        # assign variables
        self.columnListBox=columnListBox
        self.scoreTreeView=scoreTreeView
        self.dataEncode=dataEncode
        self.dataDropNaN=dataDropNaN
        self.dataShuffle=dataShuffle
        self.dataStandardization=dataStandardization
        self.dataScaling=dataScaling
        self.data=data
        self.train_page=train_page
        self.algorithm=algorithm
        self.targetColumn=targetColumn
        self.numberOfColumnsEntry=numberOfColumnsEntry








    def assignSelectedFeatures(self):

        pp = preProcess


        targetColumn=self.targetColumn.get()

        # refining data
        if (self.dataEncode.get() == 1):

            targetValue=self.data[targetColumn].unique().tolist()
            self.data = pp.labelEncoding(self.data)

            # get all the target values
            targetValueNum = self.data[targetColumn].unique().tolist()
            target_tuples = list(zip(targetValue,targetValueNum))
            target_tuples.sort(key=lambda x: x[1])
            targetValuesData = pd.DataFrame(target_tuples)


        if (self.dataDropNaN.get() == 1):
            self.data = self.data.dropna()

        if (self.dataShuffle.get() == 1):
            self.data = utils.shuffle(self.data)

        if (self.dataStandardization.get() == 1):
            self.data = pp.standardization(self.data)

        if (self.dataScaling.get() == 1):
            self.data = pp.scaling(self.data)


        # declaring the controls for train page
        epochsLabel = ct.CTkLabel(self.train_page, text="epochs: ")

        epochsEntry = ct.CTkEntry(self.train_page, width=50, height=25, corner_radius=10)
        epochsEntry.insert(0, "150")

        batchSizeLabel = ct.CTkLabel(self.train_page, text="batch size: ")

        batchSizeEntry = ct.CTkEntry(self.train_page, width=50, height=25, corner_radius=10)
        batchSizeEntry.insert(0, "10")

        nEstimatorsLabel = ct.CTkLabel(self.train_page, text="n_estimators: ")

        nEstimatorsEntry = ct.CTkEntry(self.train_page, width=50, height=25, corner_radius=10)
        nEstimatorsEntry.insert(0, "150")


        # placing the controls in train page based on algorithm
        if (self.algorithm == 'RNN LSTM'):

            epochsLabel.place(x=50, y=50)
            epochsEntry.place(x=100, y=50)
            batchSizeLabel.place(x=200, y=50)
            batchSizeEntry.place(x=265, y=50)

        elif (self.algorithm== 'Random Forest'):
             nEstimatorsLabel.place(x=50, y=50)
             nEstimatorsEntry.place(x=150, y=50)

        elif (self.algorithm == 'Dense Deep Learning'):
            epochsLabel.place(x=50, y=50)
            epochsEntry.place(x=100, y=50)
            batchSizeLabel.place(x=200, y=50)
            batchSizeEntry.place(x=265, y=50)


        # to select best features
        columnslist = list(self.data)
        columnslist.remove(targetColumn)

        Y = self.data[targetColumn].values
        X = self.data.drop(targetColumn, axis=1).values

        test = SelectKBest(score_func=chi2, k=int(self.numberOfColumnsEntry.get()))
        fit = test.fit(X, Y)

        set_printoptions(precision=2)

        feature_idx = test.get_support(indices=True)
        feature_names = self.data.columns[feature_idx]

        global selectedColumns

        selectedColumns = feature_names.values.tolist()

        scores=fit.scores_
        scores = ['%.2f' % elem for elem in scores]

        self.columnListBox.delete(0, 'end')

        # shows scores of each features
        for item in selectedColumns:
            self.columnListBox.insert("end",item)


        data_tuples = list(zip(columnslist, scores))

        data_tuples.sort(key=lambda x: x[1])

        for item in self.scoreTreeView.get_children():
            self.scoreTreeView.delete(item)

        for item in data_tuples:
            self.scoreTreeView.insert("","end", iid=item, values=item,tags=('selected'))


        newData=selectedColumns
        newData.append(targetColumn)
        self.data=self.data[newData]

        # controls for train page
        resultBox = ct.CTkTextbox(self.train_page, height=200, width=500)

        mm = makingModel(self.algorithm,self.data, targetColumn,epochsEntry,batchSizeEntry,nEstimatorsEntry,resultBox,
                         targetValuesData)


        trainData = ct.CTkButton(self.train_page, text="Train", command=mm.makeModel)
        trainData.place(x=400, y=50)



























