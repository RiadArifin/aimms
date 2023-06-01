

class changePage:


    def __init__(self,option_frame_labels,pages,count):

        self.option_frame_labels=option_frame_labels
        self.pages=pages
        self.count =count




    def move_back_page(self):

        if not self.count == 0:

            for p in self.pages:
                p.pack_forget()

            for b in self.option_frame_labels:
                b.configure(text_color="black")


            self.count -= 1
            page = self.pages[self.count]
            page.pack()
            option_button = self.option_frame_labels[self.count]
            option_button.configure(text_color='#158aff')

    def move_next_page(self):

        if not self.count > len(self.pages) - 2:

            for p in self.pages:
                p.pack_forget()

            for b in self.option_frame_labels:
                b.configure(text_color='black')


            self.count += 1

            page = self.pages[self.count]
            page.pack()

            option_button = self.option_frame_labels[self.count]
            option_button.configure(text_color='#158aff')