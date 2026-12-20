from pandas import *
from tkinter import *

###################
BACKGROUND_COLOR = "#B1DDC6"
data = read_excel("data/De Frequency Vocab.xlsx")
german_words_dic = { row["DEUTSCH"] : row["FARSI"] for (index,row) in data.iterrows() }
german_words_list = [ a for a in german_words_dic]
word_index = 0


####################
window = Tk()
window.config(bg=BACKGROUND_COLOR,width=1000,height=800,padx=25,pady=25)
####################
def cant_remember():
    canvas.itemconfig(tagOrId=card,image=card_back)
    canvas.itemconfig(tagOrId=card_title,text="English",fill="white")
    canvas.itemconfig(tagOrId=card_text,text=german_words_dic[german_words_list[word_index]],fill="white")

def remember():
    global word_index
    word_index+=1
    canvas.itemconfig(tagOrId=card_text,text=german_words_list[word_index])

# def timer():
####################

    
####################
canvas = Canvas(height=560,width=830,background=BACKGROUND_COLOR,highlightthickness=0)
card_back = PhotoImage(file="images/card_back.png")
card_front = PhotoImage(file="images/card_front.png")
right_png = PhotoImage(file="images/right.png")
wrong_png = PhotoImage(file="images/wrong.png")


card = canvas.create_image(420,280,image=card_front)
card_title = canvas.create_text(420,120,text="Deutsch",font=("Helvetica",20,"bold"))
card_text = canvas.create_text(420,300,text=german_words_list[word_index],font=("Helvetica",60,"normal"))





canvas.grid(row=1,column=1,columnspan=2)
####################
correct_button = Button(image=right_png,highlightthickness=0,command=remember)
correct_button.grid(row=2,column=2)

false_button = Button(image=wrong_png,highlightthickness=0,command=cant_remember)
false_button.grid(row=2,column=1)



window.mainloop()
