from tkinter import*
import random
root=Tk()

root.title("Rocket Launch Game")
root.geometry("500x400")
root.config(bg="blue")

class RocketLaunchGame:
    def __init__(self,master):
        master=self.master
        self.__score=0
        self.label=Label(text="Rocket Launch Game",font=(23,"bold"),bg="white",fg="black")
        self.label.pack()
        self.score_label=Label(text="Score=0 ")
        self.score_label.pack()
        self.number_label=Label(text="Number:? ")
        self.number_label.pack()
        self.message_label=Label(text="Press Launch")
        self.message_label.pack()
        self.btn=Button(text="Launch Rocket",command="launch")
        self.btn.pack()
    def launch (self):
        list=[1,2,3,4,5,6,7,8,9,10]=random.randint
        self.number_label=list
        if list>=5:
            self.__score+1
            self.message_label=["Launch sucsessful"]
        else:
            self.message_label=text=["Launch Fail"]
obj=RocketLaunchGame(root)
root.mainloop()