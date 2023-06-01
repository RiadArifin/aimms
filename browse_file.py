import pandas as pd
from tkinter import *
from tkinter import filedialog
from tkinter import ttk
import customtkinter as ct

from pre_processing_options import preProcessingOption


actualdata=[]
columnList=[]

class browseFile:


    def __init__(self,root,entry,next_btn,dataView_page,preProcessing_page,featureSelection_page,train_page):

        self.root=root
        self.entry=entry
        self.next_btn=next_btn
        self.dataView_page=dataView_page
        self.preProcessing_page=preProcessing_page
        self.featureSelection_page=featureSelection_page
        self.train_page=train_page



    def browse(self):

        # pop up to browse
        self.root.filename = filedialog.askopenfilename(initialdir="C:/", title="Select csv file(s):",
                                                   filetypes=(
                                                       ("csv file", "*.csv"), ("all files", "*.*")), multiple=True)

        # check if any csv file is selected or not
        if (len(self.root.filename) != 0):

            # clear the entry
            self.entry.delete(0, 'end')
            self.entry.insert(0, self.root.filename)

            # enable next button
            self.next_btn.configure(state=NORMAL)

            # parse through all the files to extract the data
            files = self.root.splitlist(self.root.filename)
            data = pd.concat((pd.read_csv(f,index_col=False) for f in files))

            columnList = list(data)


            # setup treeview for data view page
            r_set = data.to_numpy().tolist()

            for widgets in self.dataView_page.winfo_children():
                widgets.destroy()

            tree_scrollx = ct.CTkScrollbar(self.dataView_page, orientation=HORIZONTAL)
            tree_scrollx.pack(side=BOTTOM, fill=X)
            tree_scrolly = ct.CTkScrollbar(self.dataView_page, orientation=VERTICAL)
            tree_scrolly.pack(side=RIGHT, fill=Y)

            my_tree = ttk.Treeview(self.dataView_page, selectmode="extended", yscrollcommand=tree_scrolly.set,
                                   xscrollcommand=tree_scrollx.set, height=22)
            my_tree["columns"] = columnList
            my_tree.column("#0", width=0)
            my_tree.heading("#0", text="")

            for i in columnList:
                   my_tree.column(i, width=100, anchor='c')
                   my_tree.heading(i, text=i)


            digit = 0

            # collect the row data as list
            for dt in r_set:
                v = [r for r in dt]
                my_tree.insert("", 'end', iid=digit, values=v)
                digit = digit + 1

            tree_scrollx.configure(command=my_tree.xview)
            tree_scrolly.configure(command=my_tree.yview)
            my_tree.pack(pady=20)

            # add controls to pre-processing page
            po = preProcessingOption(self.preProcessing_page, self.featureSelection_page, self.train_page, data, columnList)

            selectAlgorithmlabel = ct.CTkLabel(self.preProcessing_page, text="Algorithm: ", font=('Bold', 15))
            selectAlgorithmlabel.place(x=50, y=50)

            algorithm = StringVar()
            algorithm.set("Please Select")
            options = ["Random Forest", "Dense Deep Learning", "RNN LSTM"]
            algorithmDropDownMenu = ct.CTkComboBox(self.preProcessing_page, values=options, variable=algorithm,
                                                   command=po.addPreProcessingOptions,width=175)
            algorithmDropDownMenu.place(x=125, y=50)