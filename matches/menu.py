from tkinter import *
import ZASTAVKA
ZASTAVKA.zastavka()
def _Menu():
    def _lvl_1(event):
        root.destroy()
        import lvl_1
        lvl_1._Lvl_1()
    def _lvl_2(event):
        root.destroy()
        import lvl_2
        lvl_2._Lvl_2()
    def _lvl_3(event):
        root.destroy()
        import lvl_3
        lvl_3._Lvl_3()    
    def _lvl_4(event):
        root.destroy()
        import lvl_4
        lvl_4._Lvl_4()
    def _bubun():
       root.destroy();
       import info;
       info._Info()
    def _exit():
        btn_3 = root.destroy()
    def press_btn(event):
        tuple_widgets = canvas.find_overlapping(event.x, event.y, event.x, event.y)
        if tuple_widgets:
            if tuple_widgets[0] == 1: 
                canvas.after(250, _bubun)
            elif tuple_widgets[0] == 2: 
                canvas.after(250, _exit)
            elif tuple_widgets[0] == 3: 
                canvas.after(250, lvl_1)
            elif tuple_widgets[0] == 4: 
                canvas.after(250, lvl_2)
            elif tuple_widgets[0] == 5: 
                canvas.after(250, lvl_4)
    root = Tk()
    root.geometry("1280x720")
    img_btn_2 = PhotoImage(file = "2.png")
    img_btn_3 = PhotoImage(file = "3.png")
    canvas = Canvas(root, width = 1300, height = 728, bg = "Purple")
    canvas.place(x = -2, y = -2)
    canvas.focus_set()
    canvas.bind("<ButtonPress-1>", lambda event: press_btn(event))
    zadanie = Label(root, text="Menu",font="Arial 40")
    zadanie.place(x=580, y=20)
    btn_2 = canvas.create_image(50, 570, image = img_btn_2)
    btn_3 = canvas.create_image(50, 670, image = img_btn_3)
    btn_4 = Button(root,text="Уровень 1", height=5,width=55)
    btn_4.place (x=450,y=100)
    btn_5 = Button(root,text="Уровень 2", height=5,width=55)
    btn_5.place (x=450,y=200)
    btn_6 = Button(root,text="Уровень 3", height=5,width=55)
    btn_6.place (x=450,y=300)
    btn_7 = Button(root,text="Уровень 4", height=5,width=55)
    btn_7.place (x=450,y=400)
    btn_4.bind('<Button-1>', _lvl_1)
    btn_6.bind('<Button-1>', _lvl_3)
    btn_5.bind('<Button-1>', _lvl_2)
    btn_7.bind('<Button-1>', _lvl_4)
    root.mainloop()
