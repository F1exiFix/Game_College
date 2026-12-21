from tkinter import *
from PIL import Image, ImageTk
from time import *
#from main import btn as btn
#btn=bbnt
def _Lvl_4():
    global A,B,C,ruka,time1,time_teck,time_bool,btn_time
    def _bubun():
       root.destroy();
       import info;
       info._Info()
    def _exit():
        btn_3 = root.destroy()
    def _proverka():
         global A,B,C,ruka,btn,time1
         print("proverka")
         if B==C:
             zadanie2.configure(text="Правильно!")
             canvas.delete(btn_1)
             btn_time=Button(root,bg='white',text='Меню',font="Arial 20",command=go_menu)
             btn_time.place(x=1000,y=500)
             time1="0"
             #btn[0]=True
             print("+")
         else:
             zadanie2.configure(text="Не правильно!")
             if time_bool==False:
                 btn_time=Button(root,bg='white',text='Заново',font="Arial 20",command=go_restart)
                 btn_time.place(x=1000,y=500)             
             print("-")
    def go_restart():
        root.destroy()
        import lvl_4
        lvl_4._Lvl_4()
    def go_menu():
        root.destroy()
        import menu
        menu._Menu()
    def press_btn(event):
        tuple_widgets = canvas.find_overlapping(event.x, event.y, event.x, event.y)
        if tuple_widgets:
            if tuple_widgets[0] == 1: 
                canvas.after(250, _proverka)
            elif tuple_widgets[0] == 2: 
                canvas.after(250, _bubun)
            elif tuple_widgets[0] == 3: 
                canvas.after(250, _exit)    
    root = Tk()
    root.geometry("1280x720")
    img_btn_1 = PhotoImage(file = "1.png")
    img_btn_2 = PhotoImage(file = "2.png")
    img_btn_3 = PhotoImage(file = "3.png")
    canvas = Canvas(root, width = 1300, height = 728, bg = "white")
    canvas.place(x = -2, y = -2)
    canvas.focus_set()
    canvas.bind("<ButtonPress-1>", lambda event: press_btn(event))
    btn_1 = canvas.create_image(50, 470, image = img_btn_1)
    btn_2 = canvas.create_image(50, 570, image = img_btn_2)
    btn_3 = canvas.create_image(50, 670, image = img_btn_3)
    zadanie = Label(root, text="Нужно убрать 2 спички так, чтобы осталось 4 равных квадрата.",font="Arial 20")
    zadanie.place(x=100, y=20)
    zadanie1 = Label(root, text="Ответ:",font="Arial 20")
    zadanie1.place(x=200, y=600)
    zadanie2 = Label(root, text="???",font="Arial 20")
    zadanie2.place(x=300, y=600)
    zadanie3 = Label(root, text="У вас осталось:",font="Arial 20")
    zadanie3.place(x=600, y=600)
    time1="30"
    time_teck=''
    time_bool=True
    zadanie4 = Label(root, text=time1,font="Arial 20")
    zadanie4.place(x=820, y=600)
    def tick():
        global time1,time_teck,time_bool
        if int(time1)>0:
            time2 = strftime('%M %S')
            #print(time2 ,time_teck)
            if time2 != time_teck:
                time_teck = time2
                time1=str(int(time1)-1)
                zadanie4.config(text=time1)
            zadanie4.after(200, tick)
        else :
            time_bool=False
    tick()
    A=[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
    B=[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
    C=[1,1,1,1,1,1,0,1,1,1,0,1,1,1,1,1,1,1]
    ruka=0
    X=250; Y=100
    def callback1(event):
        global B,ruka,time_bool
        if time_bool:
            if B[0]==1 and ruka<2:
                render_1_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_1.configure(image=render_1_2 )
                img_1.image = render_1_2
                ruka+=1
                B[0]=0
                print(B[0],ruka) 
            elif B[0]==0 and ruka<2:
                render_1=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_1.configure(image= render_1)
                img_1.image = render_1
                ruka-=1
                B[0]=1
                print(B[0],ruka)     
    def callback2(event):
        global B,ruka,time_bool
        if time_bool:
            if B[1]==1 and ruka<2:
                render_2_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_2.configure(image=render_2_2 )
                img_2.image = render_2_2
                ruka+=1
                B[1]=0
                print(B[1],ruka) 
            elif B[1]==0 and ruka>=2:
                render_2=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_2.configure(image= render_2)
                img_2.image = render_2
                ruka-=1
                B[1]=1
                print(B[1],ruka)   
    def callback3(event):
        global B,ruka,time_bool
        if time_bool:
            if B[2]==1 and ruka<2:
                render_3_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_3.configure(image=render_3_2 )
                img_3.image = render_3_2
                ruka+=1
                B[2]=0
                print(B[2],ruka) 
            elif B[2]==0 and ruka>=2:
                render_3=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_3.configure(image= render_3)
                img_3.image = render_3
                ruka-=1
                B[2]=1
                print(B[2],ruka)   
    def callback4(event):
        global B,ruka,time_bool
        if time_bool:
            if B[3]==1 and ruka<2:
                render_4_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_4.configure(image=render_4_2 )
                img_4.image = render_4_2
                ruka+=1
                B[3]=0
                print(B[3],ruka) 
            elif B[3]==0 and ruka>=2:
                render_4=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_4.configure(image= render_4)
                img_4.image = render_4
                ruka-=1
                B[3]=1
                print(B[3],ruka)   
    def callback5(event):
        global B,ruka,time_bool
        if time_bool:
            if B[4]==1 and ruka<2:
                render_5_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_5.configure(image=render_5_2 )
                img_5.image = render_5_2
                ruka+=1
                B[4]=0
                print(B[4],ruka) 
            elif B[4]==0 and ruka>=2:
                render_5=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_5.configure(image= render_5)
                img_5.image = render_5
                ruka-=1
                B[4]=1
                print(B[4],ruka)   
    def callback6(event):
        global B,ruka,time_bool
        if time_bool:
            if B[5]==1 and ruka<2:
                render_6_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_6.configure(image=render_6_2 )
                img_6.image = render_6_2
                ruka+=1
                B[5]=0
                print(B[5],ruka) 
            elif B[5]==0 and ruka>=2:
                render_6=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_6.configure(image= render_6)
                img_6.image = render_6
                ruka-=1
                B[5]=1
                print(B[5],ruka)   
    def callback7(event):
        global B,ruka,time_bool
        if time_bool:
            if B[6]==1 and ruka<2:
                render_7_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_7.configure(image=render_7_2 )
                img_7.image = render_7_2
                ruka+=1
                B[6]=0
                print(B[6],ruka) 
            elif B[6]==0 and ruka>=2:
                render_7=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_7.configure(image= render_7)
                img_7.image = render_7
                ruka-=1
                B[6]=1
                print(B[6],ruka)   
    def callback8(event):
        global B,ruka,time_bool
        if time_bool:
            if B[7]==1 and ruka<2:
                render_8_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_8.configure(image=render_8_2 )
                img_8.image = render_8_2
                ruka+=1
                B[7]=0
                print(B[7],ruka) 
            elif B[7]==0 and ruka>=2:
                render_8=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_8.configure(image= render_8)
                img_8.image = render_8
                ruka-=1
                B[7]=1
                print(B[7],ruka)   
    def callback9(event):
        global B,ruka,time_bool
        if time_bool:
            if B[8]==1 and ruka<2:
                render_9_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_9.configure(image=render_9_2 )
                img_9.image = render_9_2
                ruka+=1
                B[8]=0
                print(B[8],ruka) 
            elif B[8]==0 and ruka>=2:
                render_9=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_9.configure(image= render_9)
                img_9.image = render_9
                ruka-=1
                B[8]=1
                print(B[8],ruka)   
    def callback10(event):
        global B,ruka,time_bool
        if time_bool:
            if B[9]==1 and ruka<2:
                render_10_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_10.configure(image=render_10_2 )
                img_10.image = render_10_2
                ruka+=1
                B[9]=0
                print(B[9],ruka) 
            elif B[9]==0 and ruka>=2:
                render_10=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_10.configure(image= render_10)
                img_10.image = render_10
                ruka-=1
                B[9]=1
                print(B[9],ruka)   
    def callback11(event):
        global B,ruka,time_bool
        if time_bool:
            if B[10]==1 and ruka<2:
                render_11_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_11.configure(image=render_11_2 )
                img_11.image = render_11_2
                ruka+=1
                B[10]=0
                print(B[10],ruka) 
            elif B[10]==0 and ruka>=2:
                render_11=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_11.configure(image= render_11)
                img_11.image = render_11
                ruka-=1
                B[10]=1
                print(B[10],ruka)   
    def callback12(event):
        global B,ruka,time_bool
        if time_bool:
            if B[11]==1 and ruka<2:
                render_12_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_12.configure(image=render_12_2 )
                img_12.image = render_12_2
                ruka+=1
                B[11]=0
                print(B[11],ruka) 
            elif B[11]==0 and ruka>=2:
                render_12=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_12.configure(image= render_12)
                img_12.image = render_12
                ruka-=1
                B[11]=1
                print(B[11],ruka)   
    def callback13(event):
        global B,ruka,time_bool
        if time_bool:
            if B[12]==1 and ruka<2:
                render_13_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_13.configure(image=render_13_2 )
                img_13.image = render_13_2
                ruka+=1
                B[12]=0
                print(B[12],ruka) 
            elif B[12]==0 and ruka>=2:
                render_13=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_13.configure(image= render_13)
                img_13.image = render_13
                ruka-=1
                B[12]=1
                print(B[12],ruka)   
    def callback14(event):
        global B,ruka,time_bool
        if time_bool:
            if B[13]==1 and ruka<2:
                render_14_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_14.configure(image=render_14_2 )
                img_14.image = render_14_2
                ruka+=1
                B[13]=0
                print(B[13],ruka) 
            elif B[13]==0 and ruka>=2:
                render_14=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_14.configure(image= render_14)
                img_14.image = render_14
                ruka-=1
                B[13]=1
                print(B[13],ruka)   
    def callback15(event):
        global B,ruka,time_bool
        if time_bool:
            if B[14]==1 and ruka<2:
                render_15_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_15.configure(image=render_15_2 )
                img_15.image = render_15_2
                ruka+=1
                B[14]=0
                print(B[14],ruka) 
            elif B[14]==0 and ruka>=2:
                render_15=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_15.configure(image= render_15)
                img_15.image = render_15
                ruka-=1
                B[14]=1
                print(B[14],ruka)
    def callback16(event):
        global B,ruka,time_bool
        if time_bool:
            if B[15]==1 and ruka<2:
                render_16_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_16.configure(image=render_16_2 )
                img_16.image = render_16_2
                ruka+=1
                B[15]=0
                print(B[15],ruka) 
            elif B[15]==0 and ruka>=2:
                render_16=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_16.configure(image= render_16)
                img_16.image = render_16
                ruka-=1
                B[15]=1
                print(B[15],ruka)    
    def callback17(event):
        global B,ruka,time_bool
        if time_bool:
            if B[16]==1 and ruka<2:
                render_17_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_17.configure(image=render_17_2 )
                img_17.image = render_17_2
                ruka+=1
                B[16]=0
                print(B[16],ruka) 
            elif B[16]==0 and ruka>=2:
                render_17=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_17.configure(image= render_17)
                img_17.image = render_17
                ruka-=1
                B[16]=1
                print(B[16],ruka)     
    def callback18(event):
        global B,ruka,time_bool
        if time_bool:
            if B[17]==1 and ruka<2:
                render_18_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_18.configure(image=render_18_2 )
                img_18.image = render_18_2
                ruka+=1
                B[17]=0
                print(B[17],ruka) 
            elif B[17]==0 and ruka>=2:
                render_18=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_18.configure(image= render_18)
                img_18.image = render_18
                ruka-=1
                B[17]=1
                print(B[17],ruka)     
    #------------------------------------------------------------------------------------#
    render_1 = ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
    img_1 = Label(root, image=render_1)
    img_1.image = render_1
    img_1.place(x=X+20, y=Y)
    img_1.bind("<Button-1>", callback1)
    #----------------------------#
    load_2 = Image.open("parrot-gorizont.png")
    render_2 = ImageTk.PhotoImage(load_2)
    img_2 = Label(root, image=render_2)
    img_2.image = render_2
    img_2.place(x=X+20, y=Y+120)
    img_2.bind("<Button-1>", callback2)
    #----------------------------#
    load_3 = Image.open("parrot-gorizont.png")
    render_3 = ImageTk.PhotoImage(load_3)
    img_3 = Label(root, image=render_3)
    img_3.image = render_3
    img_3.place(x=X+20, y=Y+240)
    img_3.bind("<Button-1>", callback3)
    #----------------------------#
    load_4 = Image.open("parrot-gorizont.png")
    render_4 = ImageTk.PhotoImage(load_4)
    img_4 = Label(root, image=render_4)
    img_4.image = render_4
    img_4.place(x=X+20, y=Y+360)
    img_4.bind("<Button-1>", callback4)
    #----------------------------#
    load_5 = Image.open("parrot-gorizont.png")
    render_5 = ImageTk.PhotoImage(load_5)
    img_5 = Label(root, image=render_5)
    img_5.image = render_5
    img_5.place(x=X+140, y=Y+120)
    img_5.bind("<Button-1>", callback5)
    #----------------------------#
    load_6 = Image.open("parrot-gorizont.png")
    render_6 = ImageTk.PhotoImage(load_6)
    img_6 = Label(root, image=render_6)
    img_6.image = render_6
    img_6.place(x=X+140, y=Y+240)
    img_6.bind("<Button-1>", callback6)
    #----------------------------#
    load_7 = Image.open("parrot-gorizont.png")
    render_7 = ImageTk.PhotoImage(load_7)
    img_7 = Label(root, image=render_7)
    img_7.image = render_7
    img_7.place(x=X+140, y=Y+360)
    img_7.bind("<Button-1>", callback7)
   #----------------------------#
    load_8 = Image.open("parrot-gorizont.png")
    render_8 = ImageTk.PhotoImage(load_8)
    img_8 = Label(root, image=render_8)
    img_8.image = render_8
    img_8.place(x=X+260, y=Y+240)
    img_8.bind("<Button-1>", callback8)
    #----------------------------#
    load_9 = Image.open("parrot-gorizont.png")
    render_9 = ImageTk.PhotoImage(load_9)
    img_9 = Label(root, image=render_9)
    img_9.image = render_9
    img_9.place(x=X+260, y=Y+360)
    img_9.bind("<Button-1>", callback9)
    #----------------------------#
    load_10 = Image.open("parrot-vertikal.png")
    render_10 = ImageTk.PhotoImage(load_10)
    img_10 = Label(root, image=render_10)
    img_10.image = render_10
    img_10.place(x=X, y=Y+20)
    img_10.bind("<Button-1>", callback10)
    #----------------------------#
    load_11 = Image.open("parrot-vertikal.png")
    render_11 = ImageTk.PhotoImage(load_11)
    img_11 = Label(root, image=render_11)
    img_11.image = render_11
    img_11.place(x=X, y=Y+140)
    img_11.bind("<Button-1>", callback11)
    #----------------------------#
    load_12 = Image.open("parrot-vertikal.png")
    render_12 = ImageTk.PhotoImage(load_12)
    img_12 = Label(root, image=render_12)
    img_12.image = render_12
    img_12.place(x=X, y=Y+260)
    img_12.bind("<Button-1>", callback12)
    #----------------------------#
    load_13 = Image.open("parrot-vertikal.png")
    render_13 = ImageTk.PhotoImage(load_13)
    img_13 = Label(root, image=render_13)
    img_13.image = render_13
    img_13.place(x=X+120, y=Y+20)
    img_13.bind("<Button-1>", callback13)
    #----------------------------#
    load_14 = Image.open("parrot-vertikal.png")
    render_14 = ImageTk.PhotoImage(load_14)
    img_14 = Label(root, image=render_14)
    img_14.image = render_14
    img_14.place(x=X+120, y=Y+140)
    img_14.bind("<Button-1>", callback14)
    #----------------------------#
    load_15 = Image.open("parrot-vertikal.png")
    render_15 = ImageTk.PhotoImage(load_15)
    img_15 = Label(root, image=render_15)
    img_15.image = render_15
    img_15.place(x=X+120, y=Y+260)
    img_15.bind("<Button-1>", callback15)
    #----------------------------#
    load_16 = Image.open("parrot-vertikal.png")
    render_16 = ImageTk.PhotoImage(load_16)
    img_16 = Label(root, image=render_16)
    img_16.image = render_16
    img_16.place(x=X+240, y=Y+140)
    img_16.bind("<Button-1>", callback16)
    #----------------------------#
    load_17 = Image.open("parrot-vertikal.png")
    render_17 = ImageTk.PhotoImage(load_17)
    img_17 = Label(root, image=render_17)
    img_17.image = render_17
    img_17.place(x=X+240, y=Y+260)
    img_17.bind("<Button-1>", callback17)
    #----------------------------#
    load_18 = Image.open("parrot-vertikal.png")
    render_18 = ImageTk.PhotoImage(load_18)
    img_18 = Label(root, image=render_18)
    img_18.image = render_18
    img_18.place(x=X+360, y=Y+260)
    img_18.bind("<Button-1>", callback18)
    #------------------------------------------------------------------------------------#
    root.mainloop()