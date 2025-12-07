#Online ticket booking application program in python.

import random
import csv
from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk 
from tkinter import messagebox

def snacks():
    window6.destroy()
    global window13
    window13=Tk()
    window13.title("Snacks")
    window13.state("zoomed")
    window13.config(bg="#aa91b8")

    images= Image.open("background final.jpg")
    background_image= images.resize((1600,790), Image.Resampling.LANCZOS)
    photo_images= ImageTk.PhotoImage(background_image)
    background_poster =Label(window13,image=photo_images,relief=SUNKEN)
    background_poster.pack()

    image_= Image.open("next arroe.png")
    next_image= image_.resize((70,50), Image.Resampling.LANCZOS)
    photo_image = ImageTk.PhotoImage(next_image)
    next_button =Button(window13,image=photo_image,relief=SUNKEN,command=snacks_amount)
    next_button.place(x=1400,y=30)

    global choose1
    global choose2
    global choose3
    global choose4
    global choose5
    global choose6
    global choose7
    global choose8
    global choose9
    global choose10
    
    snack1_imgi=Image.open("pop corn.jpg")
    image1=snack1_imgi.resize((200,150), Image.Resampling.LANCZOS)
    photo_image1= ImageTk.PhotoImage(image1)

    snack2_imgi=Image.open("caramel popcorn.png")
    image2= snack2_imgi.resize((200,150), Image.Resampling.LANCZOS)
    photo_image2= ImageTk.PhotoImage(image2)

    snack3_imgi=Image.open("pop corn.jpg")
    image3=snack3_imgi.resize((200,150), Image.Resampling.LANCZOS)
    photo_image3= ImageTk.PhotoImage(image3)

    snack4_imgi=Image.open("caramel popcorn.png")
    image4=snack4_imgi.resize((200,150), Image.Resampling.LANCZOS)
    photo_image4= ImageTk.PhotoImage(image4)

    snack5_imgi=Image.open("coke.jpg")
    image5=snack5_imgi.resize((200,150), Image.Resampling.LANCZOS)
    photo_image5= ImageTk.PhotoImage(image5)

    snack6_imgi=Image.open("miranda.jpg")
    image6=snack6_imgi.resize((200,150), Image.Resampling.LANCZOS)
    photo_image6= ImageTk.PhotoImage(image6)

    snack7_imgi=Image.open("mountain dew.jpg")
    image7=snack7_imgi.resize((200,150), Image.Resampling.LANCZOS)
    photo_image7= ImageTk.PhotoImage(image7)
    
    snack8_imgi=Image.open("sweet corn.jpg")
    image8=snack8_imgi.resize((200,150), Image.Resampling.LANCZOS)
    photo_image8= ImageTk.PhotoImage(image8)

    snack9_imgi=Image.open("black forest.jpg")
    image9=snack9_imgi.resize((200,150), Image.Resampling.LANCZOS)
    photo_image9= ImageTk.PhotoImage(image9)

    snack10_imgi=Image.open("french fries.jpg")
    image10=snack10_imgi.resize((200,150), Image.Resampling.LANCZOS)
    photo_image10= ImageTk.PhotoImage(image10)

    snack11_imgi=Image.open("cold coffee.jpg")
    image11=snack11_imgi.resize((200,150), Image.Resampling.LANCZOS)
    photo_image11= ImageTk.PhotoImage(image11)
    
    snack12_imgi=Image.open("coffee.jpg")
    image12=snack12_imgi.resize((200,150), Image.Resampling.LANCZOS)
    photo_image12= ImageTk.PhotoImage(image12)

    snack1=Label(window13,
                  text="POP CORN SALTY SMALL",
                  font=("Sans serifs",12,"bold"),
                  image=photo_image1,
                  compound="top")
    snack1.place(x=70,y=100)

    label1=Label(window13,text="PRICE: 100",font=("Sans serifs",14,"bold"))
    label1.place(x=120,y=300)

    label_s1=Label(window13, text = "Qty:", 
		font = ("Times New Roman", 10))
    label_s1.place(x=70,y=350)
    a = StringVar()
    choose1 = ttk.Combobox(window13, width = 27,textvariable = a)
    choose1['values'] = (0,1,2,3,4,5,6,7,8,9,10)
    choose1.place(x=100,y=350)
    choose1.current(0)

    snack2=Label(window13,
                  text="POP CORN CARAMEL SMALL",
                  font=("Sans serifs",12,"bold"),
                  image=photo_image2,
                  compound="top")
    snack2.place(x=370,y=100)

    label2=Label(window13,text="PRICE: 150",font=("Sans serifs",14,"bold"))
    label2.place(x=440,y=300)

    label_s2=Label(window13, text = "Qty:", 
		font = ("Times New Roman", 10))
    label_s2.place(x=370,y=350)
    b = StringVar()
    choose2= ttk.Combobox(window13, width = 27,textvariable = b)
    choose2['values'] = (0,1,2,3,4,5,6,7,8,9,10)
    choose2.place(x=400,y=350)
    choose2.current(0)

    snack3=Label(window13,
                  text="POP CORN SALTY MEDIUM",
                  font=("Sans serifs",12,"bold"),
                  image=photo_image3,
                  compound="top")
    snack3.place(x=670,y=100)

    label3=Label(window13,text="PRICE: 180",font=("Sans serifs",14,"bold"))
    label3.place(x=1020,y=300)

    label_s3=Label(window13, text = "Qty:", 
		font = ("Times New Roman", 10))
    label_s3.place(x=670,y=350)
    c = StringVar()
    choose3= ttk.Combobox(window13, width = 27,textvariable = c)
    choose3['values'] = (0,1,2,3,4,5,6,7,8,9,10)
    choose3.place(x=700,y=350)
    choose3.current(0)

    snack4=Label(window13,
                  text="POP CORN CARAMEL MEDIUM",
                  font=("Sans serifs",12,"bold"),
                  image=photo_image4,
                  compound="top")
    snack4.place(x=950,y=100)

    label4=Label(window13,text="PRICE: 220",font=("Sans serifs",14,"bold"))
    label4.place(x=1020,y=300)

    label_s4=Label(window13, text = "Qty:", 
		font = ("Times New Roman", 10))
    label_s4.place(x=950,y=350)
    d = StringVar()
    choose4 = ttk.Combobox(window13, width = 27,textvariable = d)
    choose4['values'] = (0,1,2,3,4,5,6,7,8,9,10)
    choose4.place(x=980,y=350)
    choose4.current(0)

    snack5=Label(window13,
                  text="COKE 300ml",
                  font=("Sans serifs",12,"bold"),
                  image=photo_image5,
                  compound="top")
    snack5.place(x=1270,y=100)

    label5=Label(window13,text="PRICE: 80",font=("Sans serifs",14,"bold"))
    label5.place(x=1320,y=300)

    label_s5=Label(window13, text = "Qty:", 
		font = ("Times New Roman", 10))
    label_s5.place(x=1270,y=350)
    e = StringVar()
    choose5 = ttk.Combobox(window13, width = 27,textvariable = e)
    choose5['values'] = (0,1,2,3,4,5,6,7,8,9,10)
    choose5.place(x=1300,y=350)
    choose5.current(0)

    snack6=Label(window13,
                  text="MOUNTAIN DEW 300ml",
                  font=("Sans serifs",12,"bold"),
                  image=photo_image7,
                  compound="top")
    snack6.place(x=70,y=450)

    label6=Label(window13,text="PRICE: 80",font=("Sans serifs",14,"bold"))
    label6.place(x=120,y=650)

    label_s6=Label(window13, text = "Qty:", 
		font = ("Times New Roman", 10))
    label_s6.place(x=70,y=700)
    f = StringVar()
    choose6 = ttk.Combobox(window13, width = 27,textvariable = f)
    choose6['values'] = (0,1,2,3,4,5,6,7,8,9,10)
    choose6.place(x=100,y=700)
    choose6.current(0)

    snack7=Label(window13,
                  text="SWEET CORN 1(cup)",
                  font=("Sans serifs",12,"bold"),
                  image=photo_image8,
                  compound="top")
    snack7.place(x=370,y=450)

    label7=Label(window13,text="PRICE: 90",font=("Sans serifs",14,"bold"))
    label7.place(x=420,y=650)

    label_s7=Label(window13, text = "Qty:", 
		font = ("Times New Roman", 10))
    label_s7.place(x=370,y=700)
    g = StringVar()
    choose7 = ttk.Combobox(window13, width = 27,textvariable = g)
    choose7['values'] = (0,1,2,3,4,5,6,7,8,9,10)
    choose7.place(x=400,y=700)
    choose7.current(0)

    snack8=Label(window13,
                  text="BLACK FOREST CAKE 1(pc)",
                  font=("Sans serifs",12,"bold"),
                  image=photo_image9,
                  compound="top")
    snack8.place(x=670,y=450)

    label8=Label(window13,text="PRICE: 85",font=("Sans serifs",14,"bold"))
    label8.place(x=720,y=650)

    label_s8=Label(window13, text = "Qty:", 
		font = ("Times New Roman", 10))
    label_s8.place(x=670,y=700)
    h = StringVar()
    choose8 = ttk.Combobox(window13, width = 27,textvariable = h)
    choose8['values'] = (0,1,2,3,4,5,6,7,8,9,10)
    choose8.place(x=700,y=700)
    choose8.current(0)

    snack9=Label(window13,
                  text="FRENCH FRIES",
                  font=("Sans serifs",12,"bold"),
                   image=photo_image10,
                   compound="top")
    snack9.place(x=970,y=450)

    label9=Label(window13,text="PRICE: 130",font=("Sans serifs",14,"bold"))
    label9.place(x=1020,y=650)

    label_s9=Label(window13, text = "Qty:", 
		font = ("Times New Roman", 10))
    label_s9.place(x=970,y=700)
    i = StringVar()
    choose9 = ttk.Combobox(window13, width = 27,textvariable = i)
    choose9['values'] = (0,1,2,3,4,5,6,7,8,9,10)
    choose9.place(x=1000,y=700)
    choose9.current(0)

    snack10=Label(window13,
                  text="COLD COFFEE",
                  font=("Sans serifs",12,"bold"),
                   image=photo_image11,
                   compound="top")
    snack10.place(x=1270,y=450)

    label10=Label(window13,text="PRICE: 150",font=("Sans serifs",14,"bold"))
    label10.place(x=1320,y=650)

    label_s10=Label(window13, text = "Qty:", 
		font = ("Times New Roman", 10))
    label_s10.place(x=1270,y=700)
    j = StringVar()
    choose10= ttk.Combobox(window13, width = 27,textvariable = j)
    choose10['values'] = (0,1,2,3,4,5,6,7,8,9,10)
    choose10.place(x=1300,y=700)
    choose10.current(0)

    window13.mainloop()

def snacks_amount():
    global g_total
    amt1=choose1.get()
    amt2=choose2.get()
    amt3=choose3.get()
    amt4=choose4.get()
    amt5=choose5.get()
    amt6=choose6.get()
    amt7=choose7.get()
    amt8=choose8.get()
    amt9=choose9.get()
    amt10=choose10.get()
    lists=[int(amt1)*100,int(amt2)*150,int(amt3)*180,int(amt4)*220,int(amt5)*80,int(amt6)*80,int(amt7)*90,int(amt8)*85,int(amt9)*130,int(amt10)*150]
    g_total=sum(lists)
    global list_snacks
    list_snacks=[]
    if amt1!=0:
        list_snacks.append(choose1.cget("text"))
    if amt2!=0:
        list_snacks.append(choose2.cget("text"))
    if amt3!=0:
        list_snacks.append(choose3.cget("text"))
    if amt4!=0:
        list_snacks.append(choose4.cget("text"))
    if amt5!=0:
        list_snacks.append(choose5.cget("text"))
    if amt6!=0:
        list_snacks.append(choose6.cget("text"))
    if amt7!=0:
        list_snacks.append(choose7.cget("text"))
    if amt8!=0:
        list_snacks.append(choose8.cget("text"))
    if amt9!=0:
        list_snacks.append(choose9.cget("text"))
    if amt10!=0:
        list_snacks.append(choose10.cget("text"))
        print(list_snacks)
    transaction()

def bigil():
    window2.destroy()
    global window12
    window12=Tk()
    window12.title("Movie details")
    window12.config(bg="#aa91b8")
    window12.state("zoomed")

    image10= Image.open("background final.jpg")
    background_image= image10.resize((1600,790), Image.Resampling.LANCZOS)
    photo_image10= ImageTk.PhotoImage(background_image)
    background_poster =Label(window12,image=photo_image10,relief=SUNKEN)
    background_poster.pack()

    details=Label(window12,
                   text="DETAILS OF BIGIL MOVIE:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    details.place(x=100,y=50)

    censorship=Label(window12,
                   text="CENSORSHIP:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    censorship.place(x=100,y=150)
    censorship_name=Label(window12,
                   text="U/A",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    censorship_name.place(x=500,y=150)

    director=Label(window12,
                   text="DIRECTOR:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    director.place(x=100,y=200)
    director_name=Label(window12,
                   text="ATLEE",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    director_name.place(x=500,y=200)

    producer=Label(window12,
                   text="PRODUCER:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    producer.place(x=100,y=250)
    producer_name=Label(window12,
                   text="KALPATHI S.AGHORAM",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    producer_name.place(x=500,y=250)

    starring=Label(window12,
                   text="STARRING:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    starring.place(x=100,y=300)
    starring_name=Label(window12,
                   text="VIJAY, NAYANTHARA, JACKIE SHROFF, KATHIR, VIVEK",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    starring_name.place(x=500,y=300)

    music=Label(window12,
                   text="MUSICIAN:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    music.place(x=100,y=350)
    music_name=Label(window12,
                   text="A.R. RAHMAN",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    music_name.place(x=500,y=350)

    release=Label(window12,
                   text="RELEASE DATE:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    release.place(x=100,y=400)
    release_date=Label(window12,
                   text="25 OCTOBER 2019",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    release_date.place(x=500,y=400)

    running=Label(window12,
                   text="RUNNING TIME:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    running.place(x=100,y=450)
    running_time=Label(window12,
                   text="179 minutes",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    running_time.place(x=500,y=450)

    book=Button(window12,
                text="BOOK TICKETS",
                font=("Sans serifs",18,"bold"),
                command=movie_click)
    book.place(x=100,y=600)

    window12.mainloop()

def beast():
    window2.destroy()
    global window12
    window12=Tk()
    window12.title("Movie details")
    window12.config(bg="#aa91b8")
    window12.state("zoomed")

    image10= Image.open("background final.jpg")
    background_image= image10.resize((1600,790), Image.Resampling.LANCZOS)
    photo_image10= ImageTk.PhotoImage(background_image)
    background_poster =Label(window12,image=photo_image10,relief=SUNKEN)
    background_poster.pack()

    details=Label(window12,
                   text="DETAILS OF BEAST MOVIE:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    details.place(x=100,y=50)

    censorship=Label(window12,
                   text="CENSORSHIP:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    censorship.place(x=100,y=150)
    censorship_name=Label(window12,
                   text="U/A",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    censorship_name.place(x=500,y=150)

    director=Label(window12,
                   text="DIRECTOR:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    director.place(x=100,y=200)
    director_name=Label(window12,
                   text="NELSON DILIPKUMAR",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    director_name.place(x=500,y=200)

    producer=Label(window12,
                   text="PRODUCER:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    producer.place(x=100,y=250)
    producer_name=Label(window12,
                   text="KALANITHI MARAN",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    producer_name.place(x=500,y=250)

    starring=Label(window12,
                   text="STARRING:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    starring.place(x=100,y=300)
    starring_name=Label(window12,
                   text="VIJAY, POOJA HEGDE",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    starring_name.place(x=500,y=300)

    music=Label(window12,
                   text="MUSICIAN:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    music.place(x=100,y=350)
    music_name=Label(window12,
                   text="ANIRUDH RAVICHANDER",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    music_name.place(x=500,y=350)

    release=Label(window12,
                   text="RELEASE DATE:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    release.place(x=100,y=400)
    release_date=Label(window12,
                   text="13 April 2022",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    release_date.place(x=500,y=400)

    running=Label(window12,
                   text="RUNNING TIME:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    running.place(x=100,y=450)
    running_time=Label(window12,
                   text="158 minutes",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    running_time.place(x=500,y=450)

    book=Button(window12,
                text="BOOK TICKETS",
                font=("Sans serifs",18,"bold"),
                command=movie_click)
    book.place(x=100,y=600)

    window12.mainloop()

def don():
    window2.destroy()
    global window12
    window12=Tk()
    window12.title("Movie details")
    window12.config(bg="#aa91b8")
    window12.state("zoomed")

    image10= Image.open("background final.jpg")
    background_image= image10.resize((1600,790), Image.Resampling.LANCZOS)
    photo_image10= ImageTk.PhotoImage(background_image)
    background_poster =Label(window12,image=photo_image10,relief=SUNKEN)
    background_poster.pack()


    details=Label(window12,
                   text="DETAILS OF DON MOVIE:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    details.place(x=100,y=50)

    censorship=Label(window12,
                   text="CENSORSHIP:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    censorship.place(x=100,y=150)
    censorship_name=Label(window12,
                   text="U/A",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    censorship_name.place(x=500,y=150)

    director=Label(window12,
                   text="DIRECTOR:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    director.place(x=100,y=200)
    director_name=Label(window12,
                   text="CIBI CHAKRAVARTHI",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    director_name.place(x=500,y=200)

    producer=Label(window12,
                   text="PRODUCER:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    producer.place(x=100,y=250)
    producer_name=Label(window12,
                   text="ALLIRAJAH SUBASKARAN",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    producer_name.place(x=500,y=250)

    starring=Label(window12,
                   text="STARRING:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    starring.place(x=100,y=300)
    starring_name=Label(window12,
                   text="SIVAKARTHIKEYAN, PRIYANKA MOHAN, S.J.SURYA",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    starring_name.place(x=500,y=300)

    music=Label(window12,
                   text="MUSICIAN:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    music.place(x=100,y=350)
    music_name=Label(window12,
                   text="ANIRUDH RAVICHANDER",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    music_name.place(x=500,y=350)

    release=Label(window12,
                   text="RELEASE DATE:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    release.place(x=100,y=400)
    release_date=Label(window12,
                   text="13 MAY 2022",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    release_date.place(x=500,y=400)

    running=Label(window12,
                   text="RUNNING TIME:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    running.place(x=100,y=450)
    running_time=Label(window12,
                   text="163 minutes",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    running_time.place(x=500,y=450)

    book=Button(window12,
                text="BOOK TICKETS",
                font=("Sans serifs",18,"bold"),
                command=movie_click)
    book.place(x=100,y=600)

    window12.mainloop()

def thunivu():
    window2.destroy()
    global window12
    window12=Tk()
    window12.title("Movie details")
    window12.config(bg="#aa91b8")
    window12.state("zoomed")

    image10= Image.open("background final.jpg")
    background_image= image10.resize((1600,790), Image.Resampling.LANCZOS)
    photo_image10= ImageTk.PhotoImage(background_image)
    background_poster =Label(window12,image=photo_image10,relief=SUNKEN)
    background_poster.pack()

    details=Label(window12,
                   text="DETAILS OF THUNIVU MOVIE:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    details.place(x=100,y=50)

    censorship=Label(window12,
                   text="CENSORSHIP:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    censorship.place(x=100,y=150)
    censorship_name=Label(window12,
                   text="U/A",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    censorship_name.place(x=500,y=150)

    director=Label(window12,
                   text="DIRECTOR:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    director.place(x=100,y=200)
    director_name=Label(window12,
                   text="H.VINOTH",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    director_name.place(x=500,y=200)

    producer=Label(window12,
                   text="PRODUCER:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    producer.place(x=100,y=250)
    producer_name=Label(window12,
                   text="BONEY KAPOOR",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    producer_name.place(x=500,y=250)

    starring=Label(window12,
                   text="STARRING:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    starring.place(x=100,y=300)
    starring_name=Label(window12,
                   text="AJITH KUMAR, MANJU WARRIER, SAMUTHIRAKANI",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    starring_name.place(x=500,y=300)

    music=Label(window12,
                   text="MUSICIAN:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    music.place(x=100,y=350)
    music_name=Label(window12,
                   text="GHIBRAN",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    music_name.place(x=500,y=350)

    release=Label(window12,
                   text="RELEASE DATE:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    release.place(x=100,y=400)
    release_date=Label(window12,
                   text="11 JANUARY 2023",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    release_date.place(x=500,y=400)

    running=Label(window12,
                   text="RUNNING TIME:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    running.place(x=100,y=450)
    running_time=Label(window12,
                   text="146 minutes",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    running_time.place(x=500,y=450)

    book=Button(window12,
                text="BOOK TICKETS",
                font=("Sans serifs",18,"bold"),
                command=movie_click)
    book.place(x=100,y=600)

    window12.mainloop()
    
def thuppakki():
    window2.destroy()
    global window12
    window12=Tk()
    window12.title("Movie details")
    window12.config(bg="#aa91b8")
    window12.state("zoomed")

    image10= Image.open("background final.jpg")
    background_image= image10.resize((1600,790), Image.Resampling.LANCZOS)
    photo_image10= ImageTk.PhotoImage(background_image)
    background_poster =Label(window12,image=photo_image10,relief=SUNKEN)
    background_poster.pack()

    details=Label(window12,
                   text="DETAILS OF THUPPAKKI MOVIE:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    details.place(x=100,y=50)

    censorship=Label(window12,
                   text="CENSORSHIP:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    censorship.place(x=100,y=150)
    censorship_name=Label(window12,
                   text="U/A",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    censorship_name.place(x=500,y=150)

    director=Label(window12,
                   text="DIRECTOR:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    director.place(x=100,y=200)
    director_name=Label(window12,
                   text="A.R.MURUGADOSS",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    director_name.place(x=500,y=200)

    producer=Label(window12,
                   text="PRODUCER:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    producer.place(x=100,y=250)
    producer_name=Label(window12,
                   text="KALAIPULI S.THANU",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    producer_name.place(x=500,y=250)

    starring=Label(window12,
                   text="STARRING:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    starring.place(x=100,y=300)
    starring_name=Label(window12,
                   text="VIJAY, KAJAL AGGARWAL",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    starring_name.place(x=500,y=300)

    music=Label(window12,
                   text="MUSICIAN:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    music.place(x=100,y=350)
    music_name=Label(window12,
                   text="HARRIS JAYARAJ",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    music_name.place(x=500,y=350)

    release=Label(window12,
                   text="RELEASE DATE:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    release.place(x=100,y=400)
    release_date=Label(window12,
                   text="13 NOVEMBER 2012",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    release_date.place(x=500,y=400)

    running=Label(window12,
                   text="RUNNING TIME:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    running.place(x=100,y=450)
    running_time=Label(window12,
                   text="170 minutes",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    running_time.place(x=500,y=450)

    book=Button(window12,
                text="BOOK TICKETS",
                font=("Sans serifs",18,"bold"),
                command=movie_click)
    book.place(x=100,y=600)

    window12.mainloop()

def varisu():
    window2.destroy()
    global window12
    window12=Tk()
    window12.title("Movie details")
    window12.config(bg="#aa91b8")
    window12.state("zoomed")

    image10= Image.open("background final.jpg")
    background_image= image10.resize((1600,790), Image.Resampling.LANCZOS)
    photo_image10= ImageTk.PhotoImage(background_image)
    background_poster =Label(window12,image=photo_image10,relief=SUNKEN)
    background_poster.pack()


    details=Label(window12,
                   text="DETAILS OF VARISU MOVIE:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    details.place(x=100,y=50)

    censorship=Label(window12,
                   text="CENSORSHIP:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    censorship.place(x=100,y=150)
    censorship_name=Label(window12,
                   text="U/A",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    censorship_name.place(x=500,y=150)

    director=Label(window12,
                   text="DIRECTOR:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    director.place(x=100,y=200)
    director_name=Label(window12,
                   text="VAMSHI PAIDIPALLY",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    director_name.place(x=500,y=200)

    producer=Label(window12,
                   text="PRODUCER:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    producer.place(x=100,y=250)
    producer_name=Label(window12,
                   text="DIL RAJU",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    producer_name.place(x=500,y=250)

    starring=Label(window12,
                   text="STARRING:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    starring.place(x=100,y=300)
    starring_name=Label(window12,
                   text="VIJAY, RASHMIKA MANDANNA, R.SARATH KUMAR, SRIKANTH, SHAAM",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    starring_name.place(x=500,y=300)

    music=Label(window12,
                   text="MUSICIAN:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    music.place(x=100,y=350)
    music_name=Label(window12,
                   text="THAMAN.S",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    music_name.place(x=500,y=350)

    release=Label(window12,
                   text="RELEASE DATE:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    release.place(x=100,y=400)
    release_date=Label(window12,
                   text="11 JANUARY 2023",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    release_date.place(x=500,y=400)

    running=Label(window12,
                   text="RUNNING TIME:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    running.place(x=100,y=450)
    running_time=Label(window12,
                   text="175 minutes",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    running_time.place(x=500,y=450)

    book=Button(window12,
                text="BOOK TICKETS",
                font=("Sans serifs",18,"bold"),
                command=movie_click)
    book.place(x=100,y=600)

    window12.mainloop()

def thank_you():

    window10.destroy()
    global window11
    window11=Tk()
    window11.title("thank you")
    window11.config(bg="#aa91b8")
    window11.state("zoomed")
    
    image4= Image.open("thank you.jpg")
    thank_image= image4.resize((1600,790), Image.Resampling.LANCZOS)
    photo_image4 =ImageTk.PhotoImage(thank_image)
    thank_poster =Label(window11,image=photo_image4,relief=SUNKEN)
    thank_poster.pack()

    window11.mainloop()

def display_ticket():

    window5.destroy()
    global window10
    window10=Tk()
    window10.title("ticket_display")
    window10.config(bg="#aa91b8")
    window10.state("zoomed")

    image10= Image.open("background final.jpg")
    background_image= image10.resize((1600,790), Image.Resampling.LANCZOS)
    photo_image10= ImageTk.PhotoImage(background_image)
    background_poster =Label(window10,image=photo_image10,relief=SUNKEN)
    background_poster.pack()

    with open("tickets.csv") as csv_file:
        reader=csv.reader(csv_file)
        for i in reader:
            pass
        print("Your seats are:",i)

        seats=Label(window10,text="SEATS ARE:",font=("Sans serifs",18,"bold"),fg="white",bg="#002828")
        seats.place(x=500,y=250)
        seats_name=Label(window10,text=i,font=("Sans serifs",18,"bold"),fg="white",bg="#002828")
        seats_name.place(x=750,y=250)

        e_ticket=Label(window10,text="E-TICKET",font=("Sans serifs",18,"bold"),fg="white",bg="#002828")
        e_ticket.place(x=700,y=100)

        x=random.randint(1000,9000)
        y=random.randint(1000,9000)
        z=random.randint(1000,9000)
        code="AJ"+str(x)+"Bt"+str(y)+"CH"+str(z)
        print("Your ticket code is: ",code)

        image3= Image.open("WhatsApp Image 2024-09-15 at 4.55.51 PM.jpeg")
        tick_image= image3.resize((170,170), Image.Resampling.LANCZOS)
        photo_image3 = ImageTk.PhotoImage(tick_image)
        tick_poster =Label(window10,image=photo_image3,relief=SUNKEN)
        tick_poster.place(x=1200,y=80)

        confirmation=Label(window10,text="YOUR TICKET HAS BOOKED",font=("Sans serifs",18,"bold"),fg="white",bg="#002828")
        confirmation.place(x=1130,y=280)

        ticket_code1=Label(window10,text="TICKET CODE:",font=("Sans serifs",18,"bold"),fg="white",bg="#002828")
        ticket_code1.place(x=500,y=200)
        ticket_code=Label(window10,text=code,font=("Sans serifs",20,"bold"),fg="white",bg="#002828")
        ticket_code.place(x=750,y=200)

    image1= Image.open("next arroe.png")
    next_image= image1.resize((70,50), Image.Resampling.LANCZOS)
    photo_image = ImageTk.PhotoImage(next_image)
    next_button =Button(window10,image=photo_image,relief=SUNKEN,command=thank_you)
    next_button.place(x=1400,y=50)

    e_ticket=Label(window10,text="NOTE: You can view your ticket details in 'E ticket' file from c-drive in your computer",font=("Sans serifs",18,"bold"),fg="white",bg="#002828")
    e_ticket.place(x=300,y=640)

    with open("time theater.csv") as csv_file3:
        reader=csv.reader(csv_file3)
        for k in reader:
            pass
        show_timings=k[0]
        theater_names=k[1]
        theater=Label(window10,text="THEATER NAME:",font=("Sans serifs",18,"bold"),fg="white",bg="#002828")
        theater.place(x=500,y=300)
        theater_name=Label(window10,text=theater_names,font=("Sans serifs",18,"bold"),fg="white",bg="#002828")
        theater_name.place(x=750,y=300)

        timing=Label(window10,text="SHOW TIMING:",font=("Sans serifs",18,"bold"),fg="white",bg="#002828")
        timing.place(x=500,y=350)
        show_timing=Label(window10,text=show_timings,font=("Sans serifs",18,"bold"),fg="white",bg="#002828")
        show_timing.place(x=750,y=350)

        if list2 in list1:
            with open("E ticket.csv","a",newline="") as csv_file1:
                writer1=csv.writer(csv_file1)
                writer1.writerow([a1,b1,theater_names,show_timings,code])
        else:
            with open("E ticket.csv","a",newline="") as csv_file2:
                writer2=csv.writer(csv_file2)
                writer2.writerow([a,b,theater_names,show_timings,code])
        
    with open("E ticket.csv") as csv_file2:
        reader1=csv.reader(csv_file2)
        next(reader1)
        for j in reader1:
            pass
        print("User name: ",j[0])
        print("Phone number: ",j[1])
        print("Theater name: ",j[2])
        print("Show timing: ",j[3])
    window10.mainloop()

#Money Online transaction.
def transaction():
    
    window13.destroy()
    global window4
    window4=Tk()
    window4.title("transaction")
    window4.config(bg="#aa91b8")
    window4.state("zoomed")

    image1= Image.open("background final.jpg")
    background_image= image1.resize((1600,790), Image.Resampling.LANCZOS)
    photo_image = ImageTk.PhotoImage(background_image)
    background_poster =Label(window4,image=photo_image,relief=SUNKEN)
    background_poster.pack()

    label=Label(window4,text="CHOOSE UPI APP FOR TRANSACTION",font=("Sans serifs",18,"bold"),fg="white",bg="#002828")
    label.place(x=150,y=100)
    
    def gpay_process():

        window4.destroy()
        global window5
        window5=Tk()
        window5.title("online transaction")
        window5.config(bg="#aa91b8")
        window5.state("zoomed")

        image1= Image.open("background final.jpg")
        background_image= image1.resize((1600,790), Image.Resampling.LANCZOS)
        photo_image = ImageTk.PhotoImage(background_image)
        background_poster =Label(window5,image=photo_image,relief=SUNKEN)
        background_poster.pack()

        
        acc_no=Label(window5,
                     text="Enter account number:",
                     font=("Sans serifs",18,"bold"),
                     fg="white",
                     bg="#002828")
        acc_no.place(x=200,y=100)
        acc_no_entry=Entry(window5,
                     font=("Sans serifs",18,"bold"),
                     fg="black")
        acc_no_entry.place(x=500,y=100)

        ifsc=Label(window5,
                   text="Enter IFSC code:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
        ifsc.place(x=200,y=150)
        ifsc_entry=Entry(window5,
                         fg="black",
                         font=("Sans serifs",18,"bold"))
        ifsc_entry.place(x=500,y=150)

        upi_pin=Label(window5,
                      text="Enter UPI pin:",
                      font=("Sans serifs",18,"bold"),
                      fg="white",
                      bg="#002828")
        upi_pin.place(x=200,y=200)
        upi_pin_entry=Entry(window5,
                            fg="black",
                            font=("Sans serifs",18,"bold"))
        upi_pin_entry.place(x=500,y=200)

        amount=Label(window5,
                     text="Total amount:",
                     font=("Sans serifs",18,"bold"),
                     fg="white",
                     bg="#002828")
        amount.place(x=200,y=250)
        amount_entry=Entry(window5,
                           fg="black",
                           font=("Sans serifs",18,"bold"))
        amount_entry.insert(0,str((ticket_counts*200)+g_total))
        amount_entry.place(x=500,y=250)
        amount_entry.config(state=DISABLED)

        submit=Button(window5,
                      text="SUBMIT",
                      font=("Sans serifs",18,"bold"),
                      command=display_ticket)
        submit.place(x=565,y=320)
        window5.mainloop()
                     
    image1= Image.open("Gpay.png")
    gpay_image= image1.resize((70,65), Image.Resampling.LANCZOS)
    photo_image1 = ImageTk.PhotoImage(gpay_image)
    UPI1_button= Button(window4,
                        text="Google Pay",
                        font=("Sans serifs",18,"bold"),
                        image=photo_image1,
                        compound="bottom",
                        relief=SUNKEN,
                        command=gpay_process)
    UPI1_button.place(x=350,y=200)

    def phonepe_process():

        window4.destroy()
        global window5
        window5=Tk()
        window5.title("online transaction")
        window5.config(bg="#aa91b8")
        window5.state("zoomed")

        image1= Image.open("background final.jpg")
        background_image= image1.resize((1600,790), Image.Resampling.LANCZOS)
        photo_image = ImageTk.PhotoImage(background_image)
        background_poster =Label(window5,image=photo_image,relief=SUNKEN)
        background_poster.pack()

        acc_no=Label(window5,
                     text="Enter account number:",
                     font=("Sans serifs",18,"bold"),
                     fg="white",
                     bg="#002828")
        acc_no.place(x=200,y=100)
        acc_no_entry=Entry(window5,
                     font=("Sans serifs",18,"bold"),
                     fg="black")
        acc_no_entry.place(x=500,y=100)

        ifsc=Label(window5,
                   text="Enter IFSC code:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
        ifsc.place(x=200,y=150)
        ifsc_entry=Entry(window5,
                         fg="black",
                         font=("Sans serifs",18,"bold"))
        ifsc_entry.place(x=500,y=150)

        upi_pin=Label(window5,
                      text="Enter UPI pin:",
                      font=("Sans serifs",18,"bold"),
                      fg="white",
                      bg="#002828")
        upi_pin.place(x=200,y=200)
        upi_pin_entry=Entry(window5,
                            fg="black",
                            font=("Sans serifs",18,"bold"))
        upi_pin_entry.place(x=500,y=200)

        amount=Label(window5,
                     text="Total amount:",
                     font=("Sans serifs",18,"bold"),
                     fg="white",
                     bg="#002828")
        amount.place(x=200,y=250)
        amount_entry=Entry(window5,
                           fg="black",
                           font=("Sans serifs",18,"bold"))
        amount_entry.insert(0,str((ticket_counts*200)+g_total))
        amount_entry.place(x=500,y=250)
        amount_entry.config(state=DISABLED)

        submit=Button(window5,
                      text="SUBMIT",
                      font=("Sans serifs",18,"bold"),
                      command=display_ticket)
        submit.place(x=565,y=320)
        window5.mainloop()

    image2= Image.open("phonepe1.png")
    phonepe_image= image2.resize((70,65), Image.Resampling.LANCZOS)
    photo_image2 = ImageTk.PhotoImage(phonepe_image)
    UPI2_button= Button(window4,
                        text="PhonePe",
                        font=("Sans serifs",18,"bold"),
                        image=photo_image2,
                        compound="bottom",
                        relief=SUNKEN,
                        command=phonepe_process)
    UPI2_button.place(x=150,y=200)

    def paytm_process():

        window4.destroy()
        global window5
        window5=Tk()
        window5.title("online transaction")
        window5.config(bg="#aa91b8")
        window5.state("zoomed")

        image1= Image.open("background final.jpg")
        background_image= image1.resize((1600,790), Image.Resampling.LANCZOS)
        photo_image = ImageTk.PhotoImage(background_image)
        background_poster =Label(window5,image=photo_image,relief=SUNKEN)
        background_poster.pack()

        
        acc_no=Label(window5,
                     text="Enter account number:",
                     font=("Sans serifs",18,"bold"),
                     fg="white",
                     bg="#002828")
        acc_no.place(x=200,y=100)
        acc_no_entry=Entry(window5,
                     font=("Sans serifs",18,"bold"),
                     fg="black")
        acc_no_entry.place(x=500,y=100)

        ifsc=Label(window5,
                   text="Enter IFSC code:",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
        ifsc.place(x=200,y=150)
        ifsc_entry=Entry(window5,
                         fg="black",
                         font=("Sans serifs",18,"bold"))
        ifsc_entry.place(x=500,y=150)

        upi_pin=Label(window5,
                      text="Enter UPI pin:",
                      font=("Sans serifs",18,"bold"),
                      fg="white",
                      bg="#002828")
        upi_pin.place(x=200,y=200)
        upi_pin_entry=Entry(window5,
                            fg="black",
                            font=("Sans serifs",18,"bold"))
        upi_pin_entry.place(x=500,y=200)

        amount=Label(window5,
                     text="Total amount:",
                     font=("Sans serifs",18,"bold"),
                     fg="white",
                     bg="#002828")
        amount.place(x=200,y=250)
        amount_entry=Entry(window5,
                           fg="black",
                           font=("Sans serifs",18,"bold"))
        amount_entry.insert(0,str((ticket_counts*200)+g_total))
        amount_entry.place(x=500,y=250)
        amount_entry.config(state=DISABLED)

        submit=Button(window5,
                      text="SUBMIT",
                      font=("Sans serifs",18,"bold"),
                      command=display_ticket)
        submit.place(x=565,y=320)
        window5.mainloop()

    image10= Image.open("Paytm_logo.png")
    paytm_image= image10.resize((70,65), Image.Resampling.LANCZOS)
    photo_image10= ImageTk.PhotoImage(paytm_image)
    UPI10_button= Button(window4,
                        text="PayTm",
                        font=("Sans serifs",18,"bold"),
                        image=photo_image10,
                        compound="bottom",
                        relief=SUNKEN,
                        command=paytm_process)
    UPI10_button.place(x=550,y=200)
    
    window4.mainloop()

def ticket_count(time,theater):

    with open("time theater.csv","a",newline="") as csv_file:
        writer=csv.writer(csv_file)
        writer.writerow([time,theater])        
    
    window1.destroy()
    global window8
    window8=Tk()
    window8.title("ticket_count")
    window8.config(bg="#aa91b8")
    window8.state("zoomed")

    image1= Image.open("background final.jpg")
    background_image=image1.resize((1600,790),Image.Resampling.LANCZOS)
    photo_images=ImageTk.PhotoImage(background_image)
    background_poster =Label(window8,image=photo_images,relief=SUNKEN)
    background_poster.pack()

    price=Label(window8,text="PRICE PER TICKET: 200",font=("Sans serifs",18,"bold"),fg="white",bg="#002828")
    price.place(x=600,y=200)

    def ticket():
        global ticket_counts
        ticket_counts=tickets.get()
        print("Total no. of tickets are: ",ticket_counts)
        after_count()
        window8.mainloop()

    label=Label(window8,
                text="SELECT TICKETS COUNT",
                font=("Sans serifs",18,"bold"),
                fg="white",
                bg="#002828")
    label.place(x=50,y=100)

    tickets=Scale(window8,
                  from_=1,
                  to=20,
                  length=800,
                  orient=HORIZONTAL,
                  font=("Sans serifs",18,"bold"),
                  tickinter=1,
                  troughcolor="black")
    tickets.place(x=400,y=80)

    submit=Button(window8,
                 text="BOOK TICKETS",
                 font=("Sans serifs",18,"bold"),
                 command=ticket)
    submit.place(x=1260,y=100)

    image1= Image.open("cinema-5434742_1280.png")
    image= image1.resize((550,300), Image.Resampling.LANCZOS)
    photo_image = ImageTk.PhotoImage(image)
    label =Label(window8,image=photo_image,relief=SUNKEN)
    label.place(x=150,y=400)

    image2= Image.open("cinema.jpg")
    image1= image2.resize((550,300), Image.Resampling.LANCZOS)
    photo_image1 = ImageTk.PhotoImage(image1)
    label1 =Label(window8,image=photo_image1,relief=SUNKEN)
    label1.place(x=850,y=400)
    
    window8.mainloop()
    
#After showing timing and selecting timing
def after_count():
    
    window8.destroy()
    global window6
    window6=Tk()
    window6.title("Seat booking")
    window6.config(bg="#aa91b8")
    window6.state("zoomed")

    image1= Image.open("background final.jpg")
    background_image= image1.resize((1600,790), Image.Resampling.LANCZOS)
    photo_image1 = ImageTk.PhotoImage(background_image)
    background_poster =Label(window6,image=photo_image1,relief=SUNKEN)
    background_poster.pack()

    image1= Image.open("next arroe.png")
    next_image= image1.resize((70,50), Image.Resampling.LANCZOS)
    photo_image = ImageTk.PhotoImage(next_image)
    next_button =Button(window6,image=photo_image,relief=SUNKEN,command=snacks)
    next_button.place(x=1400,y=50)
    
    screen=Button(window6,
                  text="                SCREEN IS HERE               ",
                  font=("Sans serifs",18,"bold"))
    screen.place(x=500,y=50)
    a=IntVar()
    a1=Checkbutton(window6,
              text="A1",
              font=("Sans serifs",18,"bold"),
                   variable=a,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("A1"))
    a1.place(x=150,y=150)
    b=IntVar()
    a2=Checkbutton(window6,
              text="A2",
              font=("Sans serifs",18,"bold"),
                   variable=b,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("A2"))
    a2.place(x=250,y=150)
    c=IntVar()
    a3=Checkbutton(window6,
              text="A3",
              font=("Sans serifs",18,"bold"),
                   variable=c,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("A3"))
    a3.place(x=350,y=150)
    d=IntVar()
    a4=Checkbutton(window6,
              text="A4",
              font=("Sans serifs",18,"bold"),
                   variable=d,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("A4"))
    a4.place(x=450,y=150)
    e=IntVar()
    a5=Checkbutton(window6,
              text="A5",
              font=("Sans serifs",18,"bold"),
                   variable=e,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("A5"))
    a5.place(x=550,y=150)
    f=IntVar()
    a6=Checkbutton(window6,
              text="A6",
              font=("Sans serifs",18,"bold"),
                   variable=f,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("A6"))
    a6.place(x=750,y=150)
    g=IntVar()
    a7=Checkbutton(window6,
              text="A7",
              font=("Sans serifs",18,"bold"),
                   variable=g,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("A7"))
    a7.place(x=850,y=150)
    h=IntVar()
    a8=Checkbutton(window6,
              text="A8",
              font=("Sans serifs",18,"bold"),
                   variable=h,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("A8"))
    a8.place(x=950,y=150)
    i=IntVar()
    a9=Checkbutton(window6,
              text="A9",
              font=("Sans serifs",18,"bold"),
                   variable=i,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("A9"))
    a9.place(x=1050,y=150)
    j=IntVar()
    a10=Checkbutton(window6,
              text="A10",
              font=("Sans serifs",18,"bold"),
                    variable=j,
                    onvalue=1,
                    offvalue=0,
                    command=lambda:which_button("A10"))
    a10.place(x=1150,y=150)
    k=IntVar()
    b1=Checkbutton(window6,
              text="B1",
              font=("Sans serifs",18,"bold"),
                   variable=k,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("B1"))
    b1.place(x=150,y=250)
    l=IntVar()
    b2=Checkbutton(window6,
              text="B2",
              font=("Sans serifs",18,"bold"),
                   variable=l,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("B2"))
    b2.place(x=250,y=250)
    m=IntVar()
    b3=Checkbutton(window6,
              text="B3",
              font=("Sans serifs",18,"bold"),
                   variable=m,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("B3"))
    b3.place(x=350,y=250)
    n=IntVar()
    b4=Checkbutton(window6,
              text="B4",
              font=("Sans serifs",18,"bold"),
                   variable=n,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("B4"))
    b4.place(x=450,y=250)
    o=IntVar()
    b5=Checkbutton(window6,
              text="B5",
              font=("Sans serifs",18,"bold"),
                   variable=o,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("B5"))
    b5.place(x=550,y=250)
    p=IntVar()
    b6=Checkbutton(window6,
              text="B6",
              font=("Sans serifs",18,"bold"),
                   variable=p,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("B6"))
    b6.place(x=750,y=250)
    q=IntVar()
    b7=Checkbutton(window6,
              text="B7",
              font=("Sans serifs",18,"bold"),
                   variable=q,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("B7"))
    b7.place(x=850,y=250)
    r=IntVar()
    b8=Checkbutton(window6,
              text="B8",
              font=("Sans serifs",18,"bold"),
                   variable=r,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("B8"))
    b8.place(x=950,y=250)
    s=IntVar()
    b9=Checkbutton(window6,
              text="B9",
              font=("Sans serifs",18,"bold"),
                   variable=s,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("B9"))
    b9.place(x=1050,y=250)
    t=IntVar()
    b10=Checkbutton(window6,
              text="B10",
              font=("Sans serifs",18,"bold"),
                    variable=t,
                    onvalue=1,
                    offvalue=0,
                    command=lambda:which_button("B10"))
    b10.place(x=1150,y=250)
    u=IntVar()
    c1=Checkbutton(window6,
              text="C1",
              font=("Sans serifs",18,"bold"),
                   variable=u,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("C1"))
    c1.place(x=150,y=350)
    v=IntVar()
    c2=Checkbutton(window6,
              text="C2",
              font=("Sans serifs",18,"bold"),
                   variable=v,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("C2"))
    c2.place(x=250,y=350)
    w=IntVar()
    c3=Checkbutton(window6,
              text="C3",
              font=("Sans serifs",18,"bold"),
                   variable=w,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("C3"))
    c3.place(x=350,y=350)
    x=IntVar()
    c4=Checkbutton(window6,
              text="C4",
              font=("Sans serifs",18,"bold"),
                   variable=x,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("C4"))
    c4.place(x=450,y=350)
    y=IntVar()
    c5=Checkbutton(window6,
              text="C5",
              font=("Sans serifs",18,"bold"),
                   variable=y,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("C5"))
    c5.place(x=550,y=350)
    z=IntVar()
    c6=Checkbutton(window6,
              text="C6",
              font=("Sans serifs",18,"bold"),
                   variable=z,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("C6"))
    c6.place(x=750,y=350)
    ab=IntVar()
    c7=Checkbutton(window6,
              text="C7",
              font=("Sans serifs",18,"bold"),
                   variable=ab,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("C7"))
    c7.place(x=850,y=350)
    bb=IntVar()
    c8=Checkbutton(window6,
              text="C8",
              font=("Sans serifs",18,"bold"),
                   variable=bb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("C8"))
    c8.place(x=950,y=350)
    cb=IntVar()
    c9=Checkbutton(window6,
              text="C9",
              font=("Sans serifs",18,"bold"),
                   variable=cb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("C9"))
    c9.place(x=1050,y=350)
    db=IntVar()
    c10=Checkbutton(window6,
              text="C10",
              font=("Sans serifs",18,"bold"),
                    variable=db,
                    onvalue=1,
                    offvalue=0,
                    command=lambda:which_button("C10"))
    c10.place(x=1150,y=350)
    eb=IntVar()
    d1=Checkbutton(window6,
              text="D1",
              font=("Sans serifs",18,"bold"),
                   variable=eb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("D1"))
    d1.place(x=150,y=450)
    fb=IntVar()
    d2=Checkbutton(window6,
              text="D2",
              font=("Sans serifs",18,"bold"),
                   variable=fb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("D2"))
    d2.place(x=250,y=450)
    gb=IntVar()
    d3=Checkbutton(window6,
              text="D3",
              font=("Sans serifs",18,"bold"),
                   variable=gb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("D3"))
    d3.place(x=350,y=450)
    hb=IntVar()
    d4=Checkbutton(window6,
              text="D4",
              font=("Sans serifs",18,"bold"),
                   variable=hb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("D4"))
    d4.place(x=450,y=450)
    ib=IntVar()
    d5=Checkbutton(window6,
              text="D5",
              font=("Sans serifs",18,"bold"),
                   variable=ib,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("D5"))
    d5.place(x=550,y=450)
    jb=IntVar()
    d6=Checkbutton(window6,
              text="D6",
              font=("Sans serifs",18,"bold"),
                   variable=jb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("D6"))
    d6.place(x=750,y=450)
    kb=IntVar()
    d7=Checkbutton(window6,
              text="D7",
              font=("Sans serifs",18,"bold"),
                   variable=kb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("D7"))
    d7.place(x=850,y=450)
    lb=IntVar()
    d8=Checkbutton(window6,
              text="D8",
              font=("Sans serifs",18,"bold"),
                   variable=lb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("D8"))
    d8.place(x=950,y=450)
    mb=IntVar()
    d9=Checkbutton(window6,
              text="D9",
              font=("Sans serifs",18,"bold"),
                   variable=mb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("D9"))
    d9.place(x=1050,y=450)
    nb=IntVar()
    d10=Checkbutton(window6,
              text="D10",
              font=("Sans serifs",18,"bold"),
                    variable=nb,
                    onvalue=1,
                    offvalue=0,
                    command=lambda:which_button("D10"))
    d10.place(x=1150,y=450)
    ob=IntVar()
    e1=Checkbutton(window6,
              text="E1",
              font=("Sans serifs",18,"bold"),
                   variable=ob,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("E1"))
    e1.place(x=150,y=550)
    pb=IntVar()
    e2=Checkbutton(window6,
              text="E2",
              font=("Sans serifs",18,"bold"),
                   variable=pb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("E2"))
    e2.place(x=250,y=550)
    qb=IntVar()
    e3=Checkbutton(window6,
              text="E3",
              font=("Sans serifs",18,"bold"),
                   variable=qb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("E3"))
    e3.place(x=350,y=550)
    rb=IntVar()
    e4=Checkbutton(window6,
              text="E4",
              font=("Sans serifs",18,"bold"),
                   variable=rb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("E4"))
    e4.place(x=450,y=550)
    sb=IntVar()
    e5=Checkbutton(window6,
              text="E5",
              font=("Sans serifs",18,"bold"),
                   variable=sb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("E5"))
    e5.place(x=550,y=550)
    tb=IntVar()
    e6=Checkbutton(window6,
              text="E6",
              font=("Sans serifs",18,"bold"),
                   variable=tb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("E6"))
    e6.place(x=750,y=550)
    ub=IntVar()
    e7=Checkbutton(window6,
              text="E7",
              font=("Sans serifs",18,"bold"),
                   variable=ub,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("E7"))
    e7.place(x=850,y=550)
    vb=IntVar()
    e8=Checkbutton(window6,
              text="E8",
              font=("Sans serifs",18,"bold"),
                   variable=vb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("E8"))
    e8.place(x=950,y=550)
    wb=IntVar()
    e9=Checkbutton(window6,
              text="E9",
              font=("Sans serifs",18,"bold"),
                   variable=wb,
                   onvalue=1,
                   offvalue=0,
                   command=lambda:which_button("E9"))
    e9.place(x=1050,y=550)
    xb=IntVar()
    e10=Checkbutton(window6,
              text="E10",
              font=("Sans serifs",18,"bold"),
                    variable=xb,
                    onvalue=1,
                    offvalue=0,
                    command=lambda:which_button("E10"))
    e10.place(x=1150,y=550)
    
    entry=Button(window6,
                 text="ENTRY WAY",
                 font=("Sans serifs",18,"bold"))
    entry.place(x=630,y=660)

    exit_button=Button(window6,
                text="EXIT WAY",
                font=("Sans serifs",18,"bold"))
    exit_button.place(x=1350,y=150)

    exit1_button=Button(window6,
                text="EXIT WAY",
                font=("Sans serifs",18,"bold"))
    exit1_button.place(x=1350,y=550)

    list1=[]
    def which_button(button_press):
        list1.append(button_press)
        if a.get()==1:
            a1.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if b.get()==1:
            a2.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if c.get()==1:
            a3.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if d.get()==1:
            a4.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if e.get()==1:
            a5.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if f.get()==1:
            a6.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if g.get()==1:
            a7.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if h.get()==1:
            a8.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if i.get()==1:
            a9.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if j.get()==1:
            a10.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if k.get()==1:
            b1.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if l.get()==1:
            b2.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if m.get()==1:
            b3.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if n.get()==1:
            b4.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if o.get()==1:
            b5.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if p.get()==1:
            b6.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if q.get()==1:
            b7.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if r.get()==1:
            b8.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if s.get()==1:
            b9.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if t.get()==1:
            b10.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if u.get()==1:
            c1.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if v.get()==1:
            c2.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if w.get()==1:
            c3.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if x.get()==1:
            c4.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if y.get()==1:
            c5.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
        if z.get()==1:
            c6.config(state=DISABLED)
            window6.after(86400000, enable_checkbutton)
                
        if len(list1)==ticket_counts:
            with open("tickets.csv","a",newline="") as csv_file:
                writer=csv.writer(csv_file)
                writer.writerow(list1)
                csv_file.close()
            list1.clear()
            snacks()

    def enable_checkbutton():
        if a.get()==1:
            a1.config(state=NORMAL)
        if b.get()==1:
            a2.config(state=NORMAL)
        if c.get()==1:
            a3.config(state=NORMAL)
        if d.get()==1:
            a4.config(state=NORMAL)
        if e.get()==1:
            a5.config(state=NORMAL)
        if f.get()==1:
            a6.config(state=NORMAL)
        if g.get()==1:
            a7.config(state=NORMAL)
        if h.get()==1:
            a8.config(state=NORMAL)
        if i.get()==1:
            a9.config(state=NORMAL)
        if j.get()==1:
            a10.config(state=NORMAL)
        if e.get()==1:
            b1.config(state=NORMAL)
        if k.get()==1:
            b2.config(state=NORMAL)
        if l.get()==1:
            b3.config(state=NORMAL)
        if m.get()==1:
            b4.config(state=NORMAL)
        if n.get()==1:
            b5.config(state=NORMAL)
        if o.get()==1:
            b6.config(state=NORMAL)
        if p.get()==1:
            b7.config(state=NORMAL)
        if q.get()==1:
            b8.config(state=NORMAL)
            
    window6.mainloop()

#After clicking a movie
def movie_click():

    window12.destroy()
    global window1
    window1=Tk()
    window1.title("Movie click")
    window1.config(bg="#aa91b8")
    window1.state("zoomed")
    com_label=Label(window1,
                    text="THE MOVIE IS AVAILABLE IN THESE THEATRES",
                    font=("Sans serifs",18,"bold"),
                    fg="white",
                    bg="#002828")
    com_label.place(x=500,y=50)

    image1= Image.open("background final.jpg")
    background_image= image1.resize((1600,790), Image.Resampling.LANCZOS)
    photo_image = ImageTk.PhotoImage(background_image)
    background_poster =Label(window1,image=photo_image,relief=SUNKEN)
    background_poster.pack()

    theatre1=Label(window1,
                   text="Aascar cinemas",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    theatre1.place(x=50,y=100)

    t11=Button(window1,
               text="8:00 am",
               font=("Sans serifs",18,"bold"),
               command=lambda:ticket_count("8:00 am","Aascar cinemas"))
    t11.place(x=100,y=150)
    t12=Button(window1,
               text="4:00 pm",
               font=("Sans serifs",18,"bold"),
               command=lambda:ticket_count("4:00 pm","Aascar cinemas"))
    t12.place(x=250,y=150)
    t13=Button(window1,
               text="10:30 pm",
               font=("Sans serifs",18,"bold"),
               command=lambda:ticket_count("10:30 pm","Aascar cinemas"))
    t13.place(x=400,y=150)


    theatre2=Label(window1,
                   text="PVR cinemas",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    theatre2.place(x=50,y=200)
    t21=Button(window1,
               text="6:00 am",
               font=("Sans serifs",18,"bold"),
               command=lambda:ticket_count("6:00 am","PVR cinemas"))
    t21.place(x=100,y=250)
    t22=Button(window1,
               text="11:00 am",
               font=("Sans serifs",18,"bold"),
               command=lambda:ticket_count("11:00 am","PVR cinemas"))
    t22.place(x=250,y=250)
    t23=Button(window1,
               text="10:00 pm",
               font=("Sans serifs",18,"bold"),
               command=lambda:ticket_count("10:00 pm","PVR cinemas"))
    t23.place(x=400,y=250)

    theatre3=Label(window1,
                   text="INOX cinemas",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    theatre3.place(x=50,y=300)
    t31=Button(window1,
               text="8:00 am",
               font=("Sans serifs",18,"bold"),
               command=lambda:ticket_count("8:00 am","INOX cinemas"))
    t31.place(x=100,y=350)
    t32=Button(window1,
               text="2:00 pm",
               font=("Sans serifs",18,"bold"),
               command=lambda:ticket_count("2:00 pm","INOX cinemas"))
    t32.place(x=250,y=350)
    t33=Button(window1,
               text="10:40 pm",
               font=("Sans serifs",18,"bold"),
               command=lambda:ticket_count("10:40 pm","INOX cinemas"))
    t33.place(x=400,y=350)

    theatre4=Label(window1,
                   text="Vishnu cinemas",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    theatre4.place(x=50,y=400)
    t41=Button(window1,
               text="7:00 am",
               font=("Sans serifs",18,"bold"),
               command=lambda:ticket_count("7:00 am","Vishnu cinemas"))
    t41.place(x=100,y=450)
    t42=Button(window1,
               text="4:00 pm",
               font=("Sans serifs",18,"bold"),
               command=lambda:ticket_count("4:00 pm","Vishnu cinemas"))
    t42.place(x=250,y=450)
    t43=Button(window1,
               text="9:00 pm",
               font=("Sans serifs",18,"bold"),
               command=lambda:ticket_count("9:00 pm","Vishnu cinemas"))
    t43.place(x=400,y=450)

    theatre5=Label(window1,
                   text="Blue cinemas",
                   font=("Sans serifs",18,"bold"),
                   fg="white",
                   bg="#002828")
    theatre5.place(x=50,y=500)
    t51=Button(window1,
               text="9:00 am",
               font=("Sans serifs",18,"bold"),
               command=lambda:ticket_count("9:00 am","Blue cinemas"))
    t51.place(x=100,y=550)
    t52=Button(window1,
               text="3:00 pm",
               font=("Sans serifs",18,"bold"),
               command=lambda:ticket_count("3:00 pm","Blue cinemas"))
    t52.place(x=250,y=550)
    t53=Button(window1,
               text="10:00 pm",
               font=("Sans serifs",18,"bold"),
               command=lambda:ticket_count("10:00 pm","Blue cinemas"))
    t53.place(x=400,y=550)
        
    window1.mainloop()
    
#After login / sign in.
def display_movies():
    window.destroy()
    global window2
    window2=Tk()
    window2.title("Display movies")
    window2.config(bg="#aa91b8")
    window2.state("zoomed")

    image1= Image.open("background final.jpg")
    background_image= image1.resize((1600,790), Image.Resampling.LANCZOS)
    photo_images= ImageTk.PhotoImage(background_image)
    background_poster =Label(window2,image=photo_images,relief=SUNKEN)
    background_poster.pack()

    image1= Image.open("beast poster.jpg")
    beast_image= image1.resize((200,250), Image.Resampling.LANCZOS)
    photo_image1 = ImageTk.PhotoImage(beast_image)
    beast_button = Button(window2,
                          image=photo_image1,
                          relief=SUNKEN,
                          command=beast)
    beast_button.place(x=90,y=50)

    beast_label=Label(window2,
                      text="BEAST",
                      font=("Sans serifs",18,"bold"),
                      fg="white",
                      bg="#002828")
    beast_label.place(x=150,y=330)

    image2= Image.open("bigil poster.jpg")
    bigil_image= image2.resize((200,250), Image.Resampling.LANCZOS)
    photo_image2=ImageTk.PhotoImage(bigil_image)
    bigil_button=Button(window2,
                        image=photo_image2,
                        relief=SUNKEN,
                        command=bigil)
    bigil_button.place(x=320,y=50)

    bigil_label=Label(window2,
                      text="BIGIL",
                      font=("Sans serifs",18,"bold"),
                      fg="white",
                      bg="#002828")
    bigil_label.place(x=380,y=330)

    image3=Image.open("don poster.jpg")
    don_image=image3.resize((200,250), Image.Resampling.LANCZOS)
    photo_image3=ImageTk.PhotoImage(don_image)
    don_button=Button(window2,
                      image=photo_image3,
                      relief=SUNKEN,
                      command=don)
    don_button.place(x=550,y=50)

    don_label=Label(window2,
                    text="DON",
                    font=("Sans serifs",18,"bold"),
                    fg="white",
                    bg="#002828")
    don_label.place(x=625,y=330)

    image4=Image.open("thunivu poster.jpg")
    thunivu_image=image4.resize((200,250), Image.Resampling.LANCZOS)
    photo_image4=ImageTk.PhotoImage(thunivu_image)
    thunivu_button=Button(window2,
                          image=photo_image4,
                          relief=SUNKEN,
                          command=thunivu)
    thunivu_button.place(x=780,y=50)

    thunivu_label=Label(window2,
                        text="THUNIVU",
                        font=("Sans serifs",18,"bold"),
                        fg="white",
                        bg="#002828")
    thunivu_label.place(x=820,y=330)

    image5=Image.open("thuppakki poster.jpg")
    thuppakki_image=image5.resize((200,250),Image.Resampling.LANCZOS)
    photo_image5=ImageTk.PhotoImage(thuppakki_image)
    thuppakki_button=Button(window2,
                            image=photo_image5,
                            relief=SUNKEN,
                            command=thuppakki)
    thuppakki_button.place(x=1005,y=50)

    thuppakki_label=Label(window2,
                          text="THUPPAKKI",
                          font=("Sans serifs",18,"bold"),
                          fg="white",
                          bg="#002828")
    thuppakki_label.place(x=1035,y=330)

    image6=Image.open("varisu poster.jpg")
    varisu_image=image6.resize((200,250),Image.Resampling.LANCZOS)
    photo_image6=ImageTk.PhotoImage(varisu_image)
    varisu_button=Button(window2,
                         image=photo_image6,
                         relief=SUNKEN,
                         command=varisu)
    varisu_button.place(x=1230,y=50)

    varisu_label=Label(window2,
                       text="VARISU",
                       font=("Sans serifs",18,"bold"),
                       fg="white",
                       bg="#002828")
    varisu_label.place(x=1280,y=330)

    window2.mainloop()

def display_movies1():
    window3.destroy()
    global window2
    window2=Tk()
    window2.title("Display movies")
    window2.config(bg="#aa91b8")
    window2.state("zoomed")

    image1= Image.open("background final.jpg")
    background_image= image1.resize((1600,790), Image.Resampling.LANCZOS)
    photo_images= ImageTk.PhotoImage(background_image)
    background_poster =Label(window2,image=photo_images,relief=SUNKEN)
    background_poster.pack()

    image1= Image.open("beast poster.jpg")
    beast_image= image1.resize((200,250), Image.Resampling.LANCZOS)
    photo_image1 = ImageTk.PhotoImage(beast_image)
    beast_button = Button(window2,
                          image=photo_image1,
                          relief=SUNKEN,
                          command=beast)
    beast_button.place(x=90,y=50)

    beast_label=Label(window2,
                      text="BEAST",
                      font=("Sans serifs",18,"bold"),
                      fg="white",
                      bg="#002828")
    beast_label.place(x=150,y=330)

    image2= Image.open("bigil poster.jpg")
    bigil_image= image2.resize((200,250), Image.Resampling.LANCZOS)
    photo_image2=ImageTk.PhotoImage(bigil_image)
    bigil_button=Button(window2,
                        image=photo_image2,
                        relief=SUNKEN,
                        command=bigil)
    bigil_button.place(x=320,y=50)

    bigil_label=Label(window2,
                      text="BIGIL",
                      font=("Sans serifs",18,"bold"),
                      fg="white",
                      bg="#002828")
    bigil_label.place(x=380,y=330)

    image3=Image.open("don poster.jpg")
    don_image=image3.resize((200,250), Image.Resampling.LANCZOS)
    photo_image3=ImageTk.PhotoImage(don_image)
    don_button=Button(window2,
                      image=photo_image3,
                      relief=SUNKEN,
                      command=don)
    don_button.place(x=550,y=50)

    don_label=Label(window2,
                    text="DON",
                    font=("Sans serifs",18,"bold"),
                    fg="white",
                    bg="#002828")
    don_label.place(x=625,y=330)

    image4=Image.open("thunivu poster.jpg")
    thunivu_image=image4.resize((200,250), Image.Resampling.LANCZOS)
    photo_image4=ImageTk.PhotoImage(thunivu_image)
    thunivu_button=Button(window2,
                          image=photo_image4,
                          relief=SUNKEN,
                          command=thunivu)
    thunivu_button.place(x=780,y=50)

    thunivu_label=Label(window2,
                        text="THUNIVU",
                        font=("Sans serifs",18,"bold"),
                        fg="white",
                        bg="#002828")
    thunivu_label.place(x=820,y=330)

    image5=Image.open("thuppakki poster.jpg")
    thuppakki_image=image5.resize((200,250),Image.Resampling.LANCZOS)
    photo_image5=ImageTk.PhotoImage(thuppakki_image)
    thuppakki_button=Button(window2,
                            image=photo_image5,
                            relief=SUNKEN,
                            command=thuppakki)
    thuppakki_button.place(x=1005,y=50)

    thuppakki_label=Label(window2,
                          text="THUPPAKKI",
                          font=("Sans serifs",18,"bold"),
                          fg="white",
                          bg="#002828")
    thuppakki_label.place(x=1035,y=330)

    image6=Image.open("varisu poster.jpg")
    varisu_image=image6.resize((200,250),Image.Resampling.LANCZOS)
    photo_image6=ImageTk.PhotoImage(varisu_image)
    varisu_button=Button(window2,
                         image=photo_image6,
                         relief=SUNKEN,
                         command=varisu)
    varisu_button.place(x=1230,y=50)

    varisu_label=Label(window2,
                       text="VARISU",
                       font=("Sans serifs",18,"bold"),
                       fg="white",
                       bg="#002828")
    varisu_label.place(x=1280,y=330)

    window2.mainloop()

#Window for sign in page.
def sign_in():
    window.destroy()
    global window3
    window3=Tk()
    window3.title("sign in")
    window3.config(bg="#aa91b8")
    window3.state("zoomed")

    image1= Image.open("background final.jpg")
    background_image= image1.resize((1600,790), Image.Resampling.LANCZOS)
    photo_images= ImageTk.PhotoImage(background_image)
    background_poster =Label(window3,image=photo_images,relief=SUNKEN)
    background_poster.pack()

    label=Label(window3,
                text="SIGN IN TO CONTINUE",
                font=("Arial",20,"bold"),
                fg="white",
                bg="#002828")
    label.place(x=100,y=40)

    entry1=Entry(window3,
                 fg="black",
                 font=("Arial",20,"italic"))
    entry1.place(x=700,y=100)
    label1=Label(window3,
                 text="Enter your name:",
                 font=("Arial",20,"italic"),
                 fg="white",
                 bg="#002828")
    label1.place(x=100,y=100)

    entry2=Entry(window3,
                 fg="black",
                 font=("Arial",20,"italic"))
    entry2.place(x=700,y=150)
    label2=Label(window3,
                 text="Enter your contact number:",
                 font=("Arial",20,"italic"),
                 fg="white",
                 bg="#002828")
    label2.place(x=100,y=150)

    entry3=Entry(window3,
                 fg="black",
                 font=("Arial",20,"italic"))
    entry3.place(x=700,y=200)
    label3=Label(window3,
                 text="Enter your email id:",
                 font=("Arial",20,"italic"),
                 fg="white",
                 bg="#002828")
    label3.place(x=100,y=200)

    entry4=Entry(window3,
                 fg="black",
                 font=("Arial",20,"italic"))
    entry4.place(x=700,y=250)
    label4=Label(window3,
                 text="Enter your location:",
                 font=("Arial",20,"italic"),
                 fg="white",
                 bg="#002828")
    label4.place(x=100,y=250)
    
    def submit():  #Used in sign in page
        global a
        global b
        a=entry1.get()
        b=entry2.get()
        c=entry3.get()
        d=entry4.get()
        with open("user details.csv","a") as csv_file:
            writer=csv.writer(csv_file)
            value=[a,b,c,d]
            writer.writerow(value)
            csv_file.close()
        display_movies1()
    submit_button_sign=Button(window3,
                              font=("Arial",20,"italic"),
                              text="SUBMIT sign in",
                              command=submit)
    submit_button_sign.place(x=700,y=350)
    
    window3.mainloop()
    
#Window for log in page.
def login():
    window9.destroy()
    global window
    window=Tk()
    window.title("log in page")
    window.config(bg="#aa91b8")
    window.state("zoomed")

    image1= Image.open("background final.jpg")
    background_image= image1.resize((1600,790), Image.Resampling.LANCZOS)
    photo_images= ImageTk.PhotoImage(background_image)
    background_poster =Label(window,image=photo_images,relief=SUNKEN)
    background_poster.pack()

    label_log=Label(window,
                text="LOG IN TO CONTINUE",
                font=("Arial",20,"bold"),
                fg="white",
                bg="#002828")
    label_log.place(x=100,y=40)

    entry1_log=Entry(window,
             fg="black",
             font=("Arial",20,"italic"))
    entry1_log.place(x=700,y=100)
    label1_log=Label(window,
             text="Enter your name:",
             font=("Arial",20,"italic"),
             fg="white",
             bg="#002828")
    label1_log.place(x=100,y=100)

    entry2_log=Entry(window,
             fg="black",
             font=("Arial",20,"italic"))
    entry2_log.place(x=700,y=150)
    label2_log=Label(window,
             text="Enter your contact number:",
             font=("Arial",20,"italic"),
             fg="white",
             bg="#002828")
    label2_log.place(x=100,y=150)

    entry3_log=Entry(window,
             fg="black",
             font=("Arial",20,"italic"))
    entry3_log.place(x=700,y=200)
    label3_log=Label(window,
             text="Enter your mail id:",
             font=("Arial",20,"italic"),
             fg="white",
             bg="#002828")
    label3_log.place(x=100,y=200)

    entry4_log=Entry(window,
             fg="black",
             font=("Arial",20,"italic"))
    entry4_log.place(x=700,y=250)
    label4_log=Label(window,
                     text="Enter your location:",
                     font=("Arial",20,"italic"),
                     fg="white",
                     bg="#002828")
    label4_log.place(x=100,y=250)

    def verifying_login(): #Used in login page
        global a1
        global b1
        a1=entry1_log.get()
        b1=entry2_log.get()
        c1=entry3_log.get()
        d1=entry4_log.get()
        #entered values from log in page
        with open("user details.csv") as csv_file:
            reader=csv.reader(csv_file)
            next(reader)
            next(reader)
            global list2
            global list1
            list1=[]
            for i in reader:
                list1.append(i)
                
            list2=[a1,b1,c1,d1]
            if list2 in list1:
                print("You have successfully logged in")
                display_movies()
                
            else:
                print("You does not have a account with this details")
                print("Please sign in")
                messagebox.showinfo(message="You don't have a existing account")
                if messagebox.askyesno(message="Please sign in to continue"):
                    sign_in()
                else:
                    window.destroy()
                    global window18
                    window18=Tk()
                    window18.title("thank you")
                    window18.config(bg="#aa91b8")
                    window18.state("zoomed")
                    image= Image.open("thank you.jpg")
                    thank_image1= image.resize((1600,790), Image.Resampling.LANCZOS)
                    photo_image1 = ImageTk.PhotoImage(thank_image1)
                    thank_poster=Label(window18,image=photo_image1,relief=SUNKEN)
                    thank_poster.pack()
                    window18.mainloop()
                    
    submit_button_log=Button(window,
                     font=("Arial",20,"italic"),
                     text="SUBMIT login",
                     command=verifying_login)
    submit_button_log.place(x=900,y=350)
    window.mainloop()

def intro():

    import time
    global window7
    window7=Tk()
    window7.title("intro page")
    window7.config(bg="#aa91b8")
    window7.state("zoomed")
    
    image1= Image.open("intro 1.jpeg")
    intro_image= image1.resize((1600,790), Image.Resampling.LANCZOS)
    photo_image = ImageTk.PhotoImage(intro_image)
    intro_poster =Label(window7,image=photo_image,relief=SUNKEN)
    intro_poster.pack()
    window7.after(5000,login_poster)

    window7.mainloop()

def login_poster():

    window7.destroy()
    global window9
    window9=Tk()
    window9.title("Login poster")
    window9.config(bg="#aa91b8")
    window9.state("zoomed")

    image= Image.open("WhatsApp Image 2024-09-11 at 9.16.20 PM.jpeg")
    login_image= image.resize((1600,790), Image.Resampling.LANCZOS)
    photo_image = ImageTk.PhotoImage(login_image)
    login_poster =Label(window9,image=photo_image,relief=SUNKEN)
    login_poster.pack()

    log_in=Button(window9,text="            LOGIN            ",font=("Arial",20,"italic"),command=login)
    log_in.place(x=630,y=365)

    window9.mainloop()

intro()






    







