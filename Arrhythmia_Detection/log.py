from tkinter import *
from tkinter import messagebox

root=Tk()
root.title('LOGIN')
root.geometry('925x500+300+200')
root.configure(bg='#fff')
root.resizable(False,False)

img = PhotoImage(file='log3.png')
#Label(root,image='white').place(x=50, y=50)

frame=Frame(root,width=350,hight=350,bg='red')
frame.place(x=480, y=70)



heading=Label1(frame,text='sign in',fg='#57aif8',bg='white',font=('microsoft YaHei UI Light',23,'bold'))
heading.place(x=100,y=5)


root.mainloop()
