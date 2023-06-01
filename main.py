from tkinter import *
import customtkinter as ct


from change_page import changePage
from browse_file import browseFile


# setting appearence
ct.set_appearance_mode("light")

root = ct.CTk()

# declaring all the frames
main_frame = ct.CTkFrame(root)
home_page = ct.CTkFrame(main_frame)
dataView_page = ct.CTkFrame(main_frame)
preProcessing_page = ct.CTkFrame(main_frame)
featureSelection_page = ct.CTkFrame(main_frame)
train_page = ct.CTkFrame(main_frame)
options_frame = ct.CTkFrame(root)

# labels in option frame
home_label = ct.CTkLabel(options_frame, text='Home',text_color='#158aff')
home_label.place(x=10, y=50)

dataView_label = ct.CTkLabel(options_frame, text='Data')
dataView_label.place(x=10, y=100)

preProcessing_label =ct.CTkLabel(options_frame, text='Preprocess')
preProcessing_label.place(x=10, y=150)

featureSelection_label =ct.CTkLabel(options_frame, text='Features')
featureSelection_label.place(x=10, y=200)

train_label = ct.CTkLabel(options_frame, text='Train')
train_label.place(x=10, y=250)

# variebles to move buttons
count=0

pages = [home_page, dataView_page, preProcessing_page,featureSelection_page,train_page]

option_frame_labels = [home_label, dataView_label,preProcessing_label,featureSelection_label, train_label]

cp=changePage(option_frame_labels,pages,count)


# adding all the frames to root
options_frame.pack(side=LEFT)
options_frame.pack_propagate(False)
options_frame.configure(width=100, height=500)


# main frame
main_frame.pack(side=TOP)
main_frame.pack_propagate(False)
main_frame.configure(width=600, height=400)

# bottom frame
bottom_frame = ct.CTkFrame(root)
bottom_frame.pack(side=BOTTOM)
bottom_frame.pack_propagate(False)
bottom_frame.configure(width=600, height=100)

previous_btn = ct.CTkButton(bottom_frame, text="Previous",width=120,height=32,border_width=0, corner_radius=8,command=cp.move_back_page)
previous_btn.place(x=300, y=20)
next_btn = ct.CTkButton(bottom_frame, text="Next",width=120,height=32,border_width=0,corner_radius=8,command=cp.move_next_page,state=DISABLED)
next_btn.place(x=450, y=20)

# home page
home_page.pack(side=TOP)
home_page.pack_propagate(False)
home_page.configure(width=600, height=400)

label = ct.CTkLabel(home_page, text="Chose the csv file(s): ")
label.place(x=50, y=10)

entry = ct.CTkEntry(home_page,width=300,height=25,corner_radius=10)
entry.place(x=50, y=35)



data=[]
columnList=[]

bf=browseFile(root,entry,next_btn,dataView_page,preProcessing_page,featureSelection_page,train_page)

try:

   browseButton = ct.CTkButton(home_page,text="Browse",height=25,command=bf.browse)
   browseButton.place(x=360, y=35)

except Exception as e:

    error = ct.CTkLabel(home_page, text=e)
    error.place(x=50, y=45)






# data view page
dataView_page.pack(side=LEFT)
dataView_page.pack_propagate(False)
dataView_page.configure(width=600, height=500)

# pre-processing page
preProcessing_page.pack(side=TOP)
preProcessing_page.pack_propagate(False)
preProcessing_page.configure(width=600, height=400)

# feature selection page
featureSelection_page.pack(side=TOP)
featureSelection_page.pack_propagate(False)
featureSelection_page.configure(width=600, height=400)


# train page
train_page.pack(side=TOP)
train_page.pack_propagate(False)
train_page.configure(width=600, height=400)


# running the app
root.title('Aimms')
root.geometry("700x500")
root.resizable(False, False)

root.mainloop()
