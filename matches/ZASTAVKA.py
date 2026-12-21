def zastavka():
    import tkinter
    #from PIL import Image, ImageTk
    root = tkinter.Tk()
    # создаем рабочую область
    frame = tkinter.Frame(root)
    frame.grid()
    def Key(event):
        root.destroy()
    root.bind('<Key>', Key)
    #Добавим изображение
    canvas = tkinter.Canvas(root, height=700, width=600)
    #image = Image.open("studio.jpg")
    photo = tkinter.PhotoImage(file ='studio.png')
    image = canvas.create_image(0, 0, anchor='nw',image=photo)
    canvas.grid()
    root.mainloop()
