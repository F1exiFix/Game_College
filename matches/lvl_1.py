from tkinter import *
from PIL import Image, ImageTk
from time import *
#from main import btn as btn
#btn=bbnt
def _Lvl_1():
    global A,B,C,C2,ruka,time1,time_teck,time_bool,btn_time,stop
    def _bubun():
       root.destroy();
       import info;
       info._Info()
    def _exit():
        btn_3 = root.destroy()
    def _proverka():
         global A,B,C,C2,ruka,btn,time_bool,btn_time,time1
         print("proverka")
         print(B)
         print(C2)
         if B==C or B==C2:
             zadanie2.configure(text="Правильно!")
             canvas.delete(btn_1)
             btn_time=Button(root,bg='white',text='Далее',font="Arial 20",command=go_next)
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
    def go_next():
        root.destroy()
        import lvl_2
        lvl_2._Lvl_2()
    def go_restart():
        root.destroy()
        import lvl_1
        lvl_1._Lvl_1()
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
    zadanie = Label(root, text="Переложите одну спичку так, чтобы пример был решен правильно.",font="Arial 20")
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
    A=[1,1,1,1,0,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,0,1,1]
    B=[1,1,1,1,0,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,0,1,1]
    C=[1,1,1,1,0,1,1,1,1,1,1,0,1,1,1,0,1,1,1,1,1,1,0,1,1]
    C2=[1,1,1,0,0,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,1]
    ruka=False
    stop=True
    X=250; Y=100
    def callback1(event):
        global B,ruka,time_bool,stop,stop
        if time_bool and stop:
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
                stop=False
                print(B[0],ruka)     
    def callback2(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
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
                stop=False
                print(B[1],ruka)   
    def callback3(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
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
                stop=False
                print(B[2],ruka)   
    def callback4(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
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
                stop=False
                print(B[3],ruka)   
    def callback5(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[4]==1 and ruka==False:
                render_5_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_5.configure(image=render_5_2 )
                img_5.image = render_5_2
                ruka=True
                B[4]=0
                print(B[4],ruka) 
            elif B[4]==0 and ruka==True:
                render_5=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_5.configure(image= render_5)
                img_5.image = render_5
                ruka=False
                B[4]=1
                stop=False
                print(B[4],ruka)   
    def callback6(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[5]==1 and ruka==False:
                render_6_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_6.configure(image=render_6_2 )
                img_6.image = render_6_2
                ruka=True
                B[5]=0
                print(B[5],ruka) 
            elif B[5]==0 and ruka==True:
                render_6=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_6.configure(image= render_6)
                img_6.image = render_6
                ruka=False
                B[5]=1
                stop=False
                print(B[5],ruka)   
    def callback7(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[6]==1 and ruka==False:
                render_7_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_7.configure(image=render_7_2 )
                img_7.image = render_7_2
                ruka=True
                B[6]=0
                print(B[6],ruka) 
            elif B[6]==0 and ruka==True:
                render_7=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_7.configure(image= render_7)
                img_7.image = render_7
                ruka=False
                B[6]=1
                stop=False
                print(B[6],ruka)   
    def callback8(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[7]==1 and ruka==False:
                render_8_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_8.configure(image=render_8_2 )
                img_8.image = render_8_2
                ruka=True
                B[7]=0
                print(B[7],ruka) 
            elif B[7]==0 and ruka==True:
                render_8=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_8.configure(image= render_8)
                img_8.image = render_8
                ruka=False
                B[7]=1
                stop=False
                print(B[7],ruka)   
    def callback9(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[8]==1 and ruka==False:
                render_9_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_9.configure(image=render_9_2 )
                img_9.image = render_9_2
                ruka=True
                B[8]=0
                print(B[8],ruka) 
            elif B[8]==0 and ruka==True:
                render_9=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_9.configure(image= render_9)
                img_9.image = render_9
                ruka=False
                B[8]=1
                stop=False
                print(B[8],ruka)   
    def callback10(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[9]==1 and ruka==False:
                render_10_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_10.configure(image=render_10_2 )
                img_10.image = render_10_2
                ruka=True
                B[9]=0
                stop=False
                print(B[9],ruka) 
            elif B[9]==0 and ruka==True:
                render_10=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_10.configure(image= render_10)
                img_10.image = render_10
                ruka=False
                B[9]=1
                print(B[9],ruka)   
    def callback11(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[10]==1 and ruka==False:
                render_11_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_11.configure(image=render_11_2 )
                img_11.image = render_11_2
                ruka=True
                B[10]=0
                print(B[10],ruka) 
            elif B[10]==0 and ruka==True:
                render_11=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_11.configure(image= render_11)
                img_11.image = render_11
                ruka=False
                B[10]=1
                stop=False
                print(B[10],ruka)   
    def callback12(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[11]==1 and ruka==False:
                render_12_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_12.configure(image=render_12_2 )
                img_12.image = render_12_2
                ruka=True
                B[11]=0
                print(B[11],ruka) 
            elif B[11]==0 and ruka==True:
                render_12=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_12.configure(image= render_12)
                img_12.image = render_12
                ruka=False
                B[11]=1
                stop=False
                print(B[11],ruka)   
    def callback13(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[12]==1 and ruka==False:
                render_13_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_13.configure(image=render_13_2 )
                img_13.image = render_13_2
                ruka=True
                B[12]=0
                print(B[12],ruka) 
            elif B[12]==0 and ruka==True:
                render_13=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_13.configure(image= render_13)
                img_13.image = render_13
                ruka=False
                B[12]=1
                stop=False
                print(B[12],ruka)   
    def callback14(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[13]==1 and ruka==False:
                render_14_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_14.configure(image=render_14_2 )
                img_14.image = render_14_2
                ruka=True
                B[13]=0
                print(B[13],ruka) 
            elif B[13]==0 and ruka==True:
                render_14=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_14.configure(image= render_14)
                img_14.image = render_14
                ruka=False
                B[13]=1
                stop=False
                print(B[13],ruka)   
    def callback15(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[14]==1 and ruka==False:
                render_15_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_15.configure(image=render_15_2 )
                img_15.image = render_15_2
                ruka=True
                B[14]=0
                print(B[14],ruka) 
            elif B[14]==0 and ruka==True:
                render_15=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_15.configure(image= render_15)
                img_15.image = render_15
                ruka=False
                B[14]=1
                stop=False
                print(B[14],ruka)
    def callback16(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[15]==1 and ruka==False:
                render_16_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_16.configure(image=render_16_2 )
                img_16.image = render_16_2
                ruka=True
                B[15]=0
                print(B[15],ruka) 
            elif B[15]==0 and ruka==True:
                render_16=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_16.configure(image= render_16)
                img_16.image = render_16
                ruka=False
                B[15]=1
                stop=False
                print(B[15],ruka)    
    def callback17(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[16]==1 and ruka==False:
                render_17_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_17.configure(image=render_17_2 )
                img_17.image = render_17_2
                ruka=True
                B[16]=0
                print(B[16],ruka) 
            elif B[16]==0 and ruka==True:
                render_17=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_17.configure(image= render_17)
                img_17.image = render_17
                ruka=False
                B[16]=1
                stop=False
                print(B[16],ruka)     
    def callback18(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[17]==1 and ruka==False:
                render_18_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_18.configure(image=render_18_2 )
                img_18.image = render_18_2
                ruka=True
                B[17]=0
                print(B[17],ruka) 
            elif B[17]==0 and ruka==True:
                render_18=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_18.configure(image= render_18)
                img_18.image = render_18
                ruka=False
                B[17]=1
                stop=False
                print(B[17],ruka)     
    def callback19(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[18]==1 and ruka==False:
                render_19_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_19.configure(image=render_19_2 )
                img_19.image = render_19_2
                ruka=True
                B[18]=0
                print(B[18],ruka) 
            elif B[18]==0 and ruka==True:
                render_19=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_19.configure(image= render_19)
                img_19.image = render_19
                ruka=False
                B[18]=1
                stop=False
                print(B[18],ruka)     
    def callback20(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[19]==1 and ruka==False:
                render_20_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_20.configure(image=render_20_2 )
                img_20.image = render_20_2
                ruka=True
                B[19]=0
                print(B[19],ruka) 
            elif B[19]==0 and ruka==True:
                render_20=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_20.configure(image= render_20)
                img_20.image = render_20
                ruka=False
                B[19]=1
                stop=False
                print(B[19],ruka)    
    def callback25(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[24]==1 and ruka==False:
                render_25_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_25.configure(image=render_25_2 )
                img_25.image = render_25_2
                ruka=True
                B[24]=0
                print(B[24],ruka)
            elif B[24]==0 and ruka==True:
                render_25=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_25.configure(image= render_25)
                img_25.image = render_25
                ruka=False
                B[24]=1
                stop=False
                print(B[24],ruka)
    def callback24(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[23]==1 and ruka==False:
                render_24_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_24.configure(image=render_24_2 )
                img_24.image = render_24_2
                ruka=True
                B[23]=0
                print(B[23],ruka)
            elif B[23]==0 and ruka==True:
                render_24=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_24.configure(image= render_24)
                img_24.image = render_24
                ruka=False
                B[23]=1
                stop=False
                print(B[23],ruka)
    def callback23(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[22]==1 and ruka==False:
                render_23_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_23.configure(image=render_23_2 )
                img_23.image = render_23_2
                ruka=True
                B[22]=0
                print(B[22],ruka)
            elif B[22]==0 and ruka==True:
                render_23=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_23.configure(image= render_23)
                img_23.image = render_23
                ruka=False
                B[22]=1
                stop=False
                print(B[22],ruka)
    def callback22(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[21]==1 and ruka==False:
                render_22_2=ImageTk.PhotoImage(Image.open("parrot-gorizont-sera.png"))
                img_22.configure(image=render_22_2 )
                img_22.image = render_22_2
                ruka=True
                B[21]=0
                print(B[22],ruka)
            elif B[21]==0 and ruka==True:
                render_22=ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
                img_22.configure(image= render_22)
                img_22.image = render_22
                ruka=False
                B[21]=1
                stop=False
                print(B[21],ruka)
    def callback21(event):
        global B,ruka,time_bool,stop
        if time_bool and stop:
            if B[20]==1 and ruka==False:
                render_21_2=ImageTk.PhotoImage(Image.open("parrot-vertikal-sera.png"))
                img_21.configure(image=render_21_2 )
                img_21.image = render_21_2
                ruka=True
                B[20]=0
                print(B[20],ruka)
            elif B[20]==0 and ruka==True:
                render_21=ImageTk.PhotoImage(Image.open("parrot-vertikal.png"))
                img_21.configure(image= render_21)
                img_21.image = render_21
                ruka=False
                B[20]=1
                stop=False
                print(B[20],ruka)
    #------------------------------------------------------------------------------------#
    render_1 = ImageTk.PhotoImage(Image.open("parrot-gorizont.png"))
    img_1 = Label(root, image=render_1)
    img_1.image = render_1
    img_1.place(x=X, y=Y)
    img_1.bind("<Button-1>", callback1)
    #----------------------------#
    load_2 = Image.open("parrot-gorizont.png")
    render_2 = ImageTk.PhotoImage(load_2)
    img_2 = Label(root, image=render_2)
    img_2.image = render_2
    img_2.place(x=X, y=Y+120)
    img_2.bind("<Button-1>", callback2)
    #----------------------------#
    load_3 = Image.open("parrot-gorizont.png")
    render_3 = ImageTk.PhotoImage(load_3)
    img_3 = Label(root, image=render_3)
    img_3.image = render_3
    img_3.place(x=X, y=Y+240)
    img_3.bind("<Button-1>", callback3)
    #----------------------------#
    load_4 = Image.open("parrot-vertikal.png")
    render_4 = ImageTk.PhotoImage(load_4)
    img_4 = Label(root, image=render_4)
    img_4.image = render_4
    img_4.place(x=X-20, y=Y+20)
    img_4.bind("<Button-1>", callback4)
    #----------------------------#
    load_5 = Image.open("parrot-vertikal-sera.png")
    render_5 = ImageTk.PhotoImage(load_5)
    img_5 = Label(root, image=render_5)
    img_5.image = render_5
    img_5.place(x=X-20, y=Y+140)
    img_5.bind("<Button-1>", callback5)
    #----------------------------#
    load_6 = Image.open("parrot-vertikal.png")
    render_6 = ImageTk.PhotoImage(load_6)
    img_6 = Label(root, image=render_6)
    img_6.image = render_6
    img_6.place(x=X+100, y=Y+20)
    img_6.bind("<Button-1>", callback6)
    #----------------------------#
    load_7 = Image.open("parrot-vertikal.png")
    render_7 = ImageTk.PhotoImage(load_7)
    img_7 = Label(root, image=render_7)
    img_7.image = render_7
    img_7.place(x=X+100, y=Y+140)
    img_7.bind("<Button-1>", callback7)
    #------------------------------------------------------------------------------------#
    X=590; Y=100
    #------------------------------------------------------------------------------------#
    load_8 = Image.open("parrot-gorizont.png")
    render_8 = ImageTk.PhotoImage(load_8)
    img_8 = Label(root, image=render_8)
    img_8.image = render_8
    img_8.place(x=X, y=Y)
    img_8.bind("<Button-1>", callback8)
    #----------------------------#
    load_9 = Image.open("parrot-gorizont.png")
    render_9 = ImageTk.PhotoImage(load_9)
    img_9 = Label(root, image=render_9)
    img_9.image = render_9
    img_9.place(x=X, y=Y+120)
    img_9.bind("<Button-1>", callback9)
    #----------------------------#
    load_10 = Image.open("parrot-gorizont.png")
    render_10 = ImageTk.PhotoImage(load_10)
    img_10 = Label(root, image=render_10)
    img_10.image = render_10
    img_10.place(x=X, y=Y+240)
    img_10.bind("<Button-1>", callback10)
    #----------------------------#
    load_11 = Image.open("parrot-vertikal.png")
    render_11 = ImageTk.PhotoImage(load_11)
    img_11 = Label(root, image=render_11)
    img_11.image = render_11
    img_11.place(x=X-20, y=Y+20)
    img_11.bind("<Button-1>", callback11)
    #----------------------------#
    load_12 = Image.open("parrot-vertikal-sera.png")
    render_12 = ImageTk.PhotoImage(load_12)
    img_12 = Label(root, image=render_12)
    img_12.image = render_12
    img_12.place(x=X-20, y=Y+140)
    img_12.bind("<Button-1>", callback12)
    #----------------------------#
    load_13 = Image.open("parrot-vertikal-sera.png")
    render_13 = ImageTk.PhotoImage(load_13)
    img_13 = Label(root, image=render_13)
    img_13.image = render_13
    img_13.place(x=X+100, y=Y+20)
    img_13.bind("<Button-1>", callback13)
    #----------------------------#
    load_14 = Image.open("parrot-vertikal.png")
    render_14 = ImageTk.PhotoImage(load_14)
    img_14 = Label(root, image=render_14)
    img_14.image = render_14
    img_14.place(x=X+100, y=Y+140)
    img_14.bind("<Button-1>", callback14)
    #------------------------------------------------------------------------------------#
    X=960; Y=100
    #------------------------------------------------------------------------------------#
    load_15 = Image.open("parrot-gorizont.png")
    render_15 = ImageTk.PhotoImage(load_15)
    img_15 = Label(root, image=render_15)
    img_15.image = render_15
    img_15.place(x=X, y=Y)
    img_15.bind("<Button-1>", callback15)
    #----------------------------#
    load_16 = Image.open("parrot-gorizont.png")
    render_16 = ImageTk.PhotoImage(load_16)
    img_16 = Label(root, image=render_16)
    img_16.image = render_16
    img_16.place(x=X, y=Y+120)
    img_16.bind("<Button-1>", callback16)
    #----------------------------#
    load_17 = Image.open("parrot-gorizont.png")
    render_17 = ImageTk.PhotoImage(load_17)
    img_17 = Label(root, image=render_17)
    img_17.image = render_17
    img_17.place(x=X, y=Y+240)
    img_17.bind("<Button-1>", callback17)
    #----------------------------#
    load_18 = Image.open("parrot-vertikal.png")
    render_18 = ImageTk.PhotoImage(load_18)
    img_18 = Label(root, image=render_18)
    img_18.image = render_18
    img_18.place(x=X-20, y=Y+20)
    img_18.bind("<Button-1>", callback18)
    #----------------------------#
    load_19 = Image.open("parrot-vertikal.png")
    render_19 = ImageTk.PhotoImage(load_19)
    img_19 = Label(root, image=render_19)
    img_19.image = render_19
    img_19.place(x=X-20, y=Y+140)
    img_19.bind("<Button-1>", callback19)
    #----------------------------#
    load_20 = Image.open("parrot-vertikal.png")
    render_20 = ImageTk.PhotoImage(load_20)
    img_20 = Label(root, image=render_20)
    img_20.image = render_20
    img_20.place(x=X+100, y=Y+20)
    img_20.bind("<Button-1>", callback20)
    #----------------------------#
    load_21 = Image.open("parrot-vertikal.png")
    render_21 = ImageTk.PhotoImage(load_21)
    img_21 = Label(root, image=render_21)
    img_21.image = render_21
    img_21.place(x=X+100, y=Y+140)
    img_21.bind("<Button-1>", callback21)
    #------------------------------------------------------------------------------------#
    #Плюс и Равно
    #------------------------------------------------------------------------------------#
    load_22 = Image.open("parrot-gorizont.png")
    render_22 = ImageTk.PhotoImage(load_22)
    img_22 = Label(root, image=render_22)
    img_22.image = render_22
    img_22.place(x=400, y=230)
    img_22.bind("<Button-1>", callback22)
    #----------------------------#
    load_23 = Image.open("parrot-vertikal-sera.png")
    render_23 = ImageTk.PhotoImage(load_23)
    img_23 = Label(root, image=render_23)
    img_23.image = render_23
    img_23.place(x=445, y=190)
    img_23.bind("<Button-1>", callback23)
    #----------------------------#
    load_24 = Image.open("parrot-gorizont.png")
    render_24 = ImageTk.PhotoImage(load_24)
    img_24 = Label(root, image=render_24)
    img_24.image = render_24
    img_24.place(x=780, y=210)
    img_24.bind("<Button-1>", callback24)
    #----------------------------#
    load_25 = Image.open("parrot-gorizont.png")
    render_25 = ImageTk.PhotoImage(load_25)
    img_25 = Label(root, image=render_25)
    img_25.image = render_25
    img_25.place(x=780, y=240)
    img_25.bind("<Button-1>", callback25)
    #------------------------------------------------------------------------------------#
    root.mainloop()