from tkinter import *
from PIL import Image, ImageTk
def _Info():
    global A,B,ruka
    def _menu():
        root.destroy()
        import menu
        menu._Menu()
    def _exit():
        btn_3 = root.destroy()
    def press_btn(event):
        tuple_widgets = canvas.find_overlapping(event.x, event.y, event.x, event.y)
        if tuple_widgets:
            if tuple_widgets[0] == 1: 
                canvas.after(250, _menu)
            elif tuple_widgets[0] == 2: 
                canvas.after(250, _exit)
    root = Tk()
    root.geometry("1280x720")
    img_btn_2 = PhotoImage(file = "2.png")
    img_btn_3 = PhotoImage(file = "3.png")
    canvas = Canvas(root, width = 1300, height = 728, bg = "white")
    canvas.place(x = -2, y = -2)
    canvas.focus_set()
    canvas.bind("<ButtonPress-1>", lambda event: press_btn(event))
    btn_2 = canvas.create_image(50, 570, image = img_btn_2)
    btn_3 = canvas.create_image(50, 670, image = img_btn_3)
    txt = Text( width = 100, height=100, bg = "purple", fg='white', wrap= WORD)
    f = open("info.txt", "r")
    s = f.read()
    txt.insert(END, s)
    f.close()
    txt.pack()
    A=[1,1,1,1,0,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,0,1,1]
    B=[1,1,1,1,0,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,0,1,1]
    ruka=False
    X=50; Y=50
    def callback1(event):
        global B,ruka
        if B[0]==1 and ruka==False:
            render_1_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
            img_1.configure(image=render_1_2 )
            img_1.image = render_1_2
            ruka=True
            B[0]=0
            print(B[0],ruka) 
        elif B[0]==0 and ruka==True:
            render_1=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
            img_1.configure(image= render_1)
            img_1.image = render_1
            ruka=False
            B[0]=1
            print(B[0],ruka)     
    def callback2(event):
        global B,ruka
        if B[1]==1 and ruka==False:
            render_2_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
            img_2.configure(image=render_2_2 )
            img_2.image = render_2_2
            ruka=True
            B[1]=0
            print(B[1],ruka) 
        elif B[1]==0 and ruka==True:
            render_2=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
            img_2.configure(image= render_2)
            img_2.image = render_2
            ruka=False
            B[1]=1
            print(B[1],ruka)
    def callback3(event):
        global B,ruka
        if B[2]==1 and ruka==False:
            render_3_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
            img_3.configure(image=render_3_2 )
            img_3.image = render_3_2
            ruka=True
            B[2]=0
            print(B[2],ruka) 
        elif B[2]==0 and ruka==True:
            render_3=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
            img_3.configure(image= render_3)
            img_3.image = render_3
            ruka=False
            B[2]=1
            print(B[2],ruka)   
    def callback4(event):
        global B,ruka
        if B[3]==1 and ruka==False:
            render_4_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
            img_4.configure(image=render_4_2 )
            img_4.image = render_4_2
            ruka=True
            B[3]=0
            print(B[3],ruka) 
        elif B[3]==0 and ruka==True:
            render_4=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
            img_4.configure(image= render_4)
            img_4.image = render_4
            ruka=False
            B[3]=1
            print(B[3],ruka)
    render_1 = ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
    img_1 = Label(root, image=render_1)
    img_1.image = render_1
    img_1.place(x=X, y=Y+20)
    img_1.bind("<Button-1>", callback1)
    #----------------------------#
    load_2 = Image.open("parrot-gorizont.png")
    render_2 = ImageTk.PhotoImage(load_2)
    img_2 = Label(root, image=render_2)
    img_2.image = render_2
    img_2.place(x=X, y=Y+60)
    img_2.bind("<Button-1>", callback2)
    #----------------------------#
    load_3 = Image.open("parrot-gorizont.png")
    render_3 = ImageTk.PhotoImage(load_3)
    img_3 = Label(root, image=render_3)
    img_3.image = render_3
    img_3.place(x=X, y=Y+100)
    img_3.bind("<Button-1>", callback3)
    #----------------------------#
    load_4 = Image.open("parrot-vertikal.png")
    render_4 = ImageTk.PhotoImage(load_4)
    img_4 = Label(root, image=render_4)
    img_4.image = render_4
    img_4.place(x=X-20, y=Y+20)
    img_4.bind("<Button-1>", callback4)
    root.mainloop()
