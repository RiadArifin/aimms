from tkinter import *
import customtkinter as ct
from tkinter import ttk

from feature_selection import featureSelection



class preProcessingOption:





    def __init__(self,preProcessing_page,featureSelection_page,train_page,data,columnList):

        # clean up pages in case new data or options are being
        for widgets in preProcessing_page.winfo_children():
            widgets.destroy()

        for widgets in featureSelection_page.winfo_children():
            widgets.destroy()

        for widgets in train_page.winfo_children():
            widgets.destroy()



        # assign variables
        self.featureSelection_page=featureSelection_page
        self.train_page=train_page
        self.data=data
        self.columnList=columnList

        self.dataEncode = IntVar()
        self.dataEncode_Checkbox = ct.CTkCheckBox(preProcessing_page, text="Encode",variable=self.dataEncode)

        self.dataDropNaN = IntVar()
        self.dataDropNaN_Checkbox = ct.CTkCheckBox(preProcessing_page, text="drop NaN", variable=self.dataDropNaN)

        self.dataShuffle = IntVar()
        self.dataShuffle_Checkbox = ct.CTkCheckBox(preProcessing_page, text="shuffle", variable=self.dataShuffle)

        self.dataStandardization = IntVar()
        self.dataStandardization_Checkbox = ct.CTkCheckBox(preProcessing_page, text="Standardize",
                                                           variable=self.dataStandardization)

        self.dataScaling = IntVar()
        self.dataScaling_Checkbox = ct.CTkCheckBox(preProcessing_page, text="Scale",variable=self.dataScaling)



    def addPreProcessingOptions(self,algorithm):


        # placing checkboxes
        self.dataEncode_Checkbox.place(x=50, y=200)
        self.dataDropNaN_Checkbox.place(x=50, y=250)
        self.dataShuffle_Checkbox.place(x=50, y=300)
        self.dataStandardization_Checkbox.place(x=300, y=200)
        self.dataScaling_Checkbox.place(x=300, y=250)

        targetColumn = StringVar()
        targetColumn.set("Please Select")


        # selecting state of the check boxes
        if (algorithm == 'RNN LSTM'):

            self.dataEncode_Checkbox.select()
            self.dataStandardization_Checkbox.deselect()
            self.dataScaling_Checkbox.deselect()
            self.dataShuffle_Checkbox.deselect()
            self.dataDropNaN_Checkbox.deselect()



        elif (algorithm== 'Random Forest'):
            self.dataEncode_Checkbox.select()
            self.dataStandardization_Checkbox.select()
            self.dataScaling_Checkbox.deselect()
            self.dataShuffle_Checkbox.select()
            self.dataDropNaN_Checkbox.deselect()

        elif (algorithm == 'Dense Deep Learning'):
            self.dataEncode_Checkbox.select()
            self.dataScaling_Checkbox.select()
            self.dataStandardization_Checkbox.deselect()
            self.dataShuffle_Checkbox.select()
            self.dataDropNaN_Checkbox.deselect()


        # adding controls to feature selection page
        columnListBoxLabel = ct.CTkLabel(self.featureSelection_page, text="Selected Columns")
        columnListBoxLabel.place(x=365, y=80)

        #columnListBoxFrame = ct.CTkFrame(self.featureSelection_page)
        listScrollbar=ct.CTkScrollbar(self.featureSelection_page, orientation=VERTICAL)
        columnListBox = Listbox(self.featureSelection_page, height=20, width=40)#,yscrollcommand=listScrollbar.set)
        #columnListBox=ct.CTkTextbox(self.train_page, height=20, width=40)
        #listScrollbar.configure(command=columnListBox.yview)
        #listScrollbar.pack(side=RIGHT,fill=Y)


        #columnListBoxFrame.pack(side=RIGHT)
        #columnListBoxFrame.pack_propagate(False)
        #columnListBoxFrame.configure(height=20, width=40)
        #columnListBoxFrame.place(x=200, y=300)
        columnListBox.place(x=400, y=125)

        scoreTreeViewLabel = ct.CTkLabel(self.featureSelection_page, text="Scores of Columns")
        scoreTreeViewLabel.place(x=105, y=80)

        scoreTreeView = ttk.Treeview(self.featureSelection_page, selectmode="extended", height=15)
        scoreTreeView["columns"] = ("Column", "Score")
        scoreTreeView.column("#0", width=0)
        scoreTreeView.heading("#0", text="")
        scoreTreeView.column("Column", width=150, anchor='c')
        scoreTreeView.heading("Column", text="Column")
        scoreTreeView.column("Score", width=150, anchor='c')
        scoreTreeView.heading("Score", text="Score")

        scoreTreeView.place(x=50, y=125)
        self.data=self.data.loc[:, ~self.data.columns.str.contains('^Unnamed')]

        defaultColumnNumber = round(((len(self.data.columns) - 1)/2))

        numberOfColumnsLabel = ct.CTkLabel(self.featureSelection_page, text="Number of Columns: ",font=('Bold', 15))
        numberOfColumnsLabel.place(x=25, y=25)

        numberOfColumnsEntry = ct.CTkEntry(self.featureSelection_page, width=50, height=30, corner_radius=10)
        numberOfColumnsEntry.insert(0, str(defaultColumnNumber))
        numberOfColumnsEntry.place(x=175, y=25)





        targetColumnLabel = ct.CTkLabel(self.featureSelection_page, text="Target Column: ", font=('Bold', 15))
        targetColumnLabel.place(x=275, y=25)

        targetColumnDropDown = ct.CTkComboBox(self.featureSelection_page, values=self.columnList, variable=targetColumn)
        targetColumnDropDown.set("Please Select")
        targetColumnDropDown.place(x=400, y=25)


        fs = featureSelection(columnListBox, scoreTreeView,self.dataEncode, self.dataDropNaN,self.dataShuffle,
            self.dataStandardization,self.dataScaling,self.data,self.train_page,algorithm,targetColumn,
                              numberOfColumnsEntry)

        selection_btn = ct.CTkButton(self.featureSelection_page, text="Select", command=fs.assignSelectedFeatures)
        selection_btn.place(x=200, y=365)
























