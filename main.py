# class card:
#     def __init__(self, value, suit):
#         self.value=value
#         self.suit=suit
        
#     def __str__(self):
#         names=['Jack', 'Queen','King', 'Ace']
#         if self.value<=10:
#             return '{} of {}'.format(self.value, self.suit)
#         else:
#             return '{} of {}'.format(names[self.value-11], self.suit)
# import random

# class card_group:
#     def __init__(self, cards=[]):
#         self.cards=cards
#     def nextCard(self):
#         return self.cards.pop(0)
#     def hasCard(self):
#         return len(self.cards)>0
#     def size(self):
#         return len(self.cards)
#     def shuffle(self):
#         random.shuffle(self.cards)

# class Standard_deck(card_group):
#     def __init__(self):
#         self.cards=[]
#         for s in ['Hearts', 'Diamonds', 'Clubs', 'Spades']:
#             for v in range(2,15):
#                 self.cards.append(card(v,s))
     
# class Pinochle_deck(card_group):
#     def __init__(self):
#         self.cards=[]
#         for s in ['Hearts', 'Diamonds', 'Clubs', 'Spades']*2:
#             for v in range(9,15):
#                 self.cards.append(card(v,s))
                
# deck=Standard_deck()
# deck.shuffle()

# new_card=deck.nextCard()
# print('\n', new_card)
# choice=input('Higher (h) or lower (l): ')
# streak=0

# while (choice=='h' or choice=='l'):
#     if not deck.hasCard():
#         deck=Standard_deck()
#         deck.shuffle()
        
#     old_card=new_card
#     new_card=deck.nextCard()
    
#     if ((choice.lower()=='h' and new_card.value>old_card.value) or\
#         (choice.lower()=='l' and new_card.value<old_card.value)):
#         streak=streak+1
#         print("Right! That's", streak, "in a row!")
#     elif (choice.lower()=='h' and new_card.value<old_card.value or\
#         choice.lower()=='l' and new_card.value>old_card.value):
#         streak=0 
#         print('Wrong. ')
#     else:
#         print('Push.')
        
#     print('\n', new_card)
#     choice=input('Higher (h) or lower (l): ')        
            
            
        
        
# class tic_tac_toe:
#     def __init__(self):
#         self.B = [[0,0,0],[0,0,0],[0,0,0]]
#         self.player = 1

#     def get_open_spots(self):
#         return [[r,c] for r in range(3) for c in range(3) if self.B[r][c]==0]

#     def is_valid_move(self,r,c):
#         return 0<=r<=2 and 0<=c<=2 and self.B[r][c]==0

#     def make_move(self,r,c):
#         if self.is_valid_move(r,c):
#             self.B[r][c] = self.player
#             self.player = (self.player+2)%2 + 1

#     def check_for_winner(self):
#         for c in range(3):
#             if self.B[0][c]==self.B[1][c]==self.B[2][c]!=0:
#                 return self.B[0][c]
#         for r in range(3):
#             if self.B[r][0]==self.B[r][1]==self.B[r][2]!=0:
#                 return self.B[r][0]
#         if self.B[0][0]==self.B[1][1]==self.B[2][2]!=0:
#             return self.B[0][0]
#         if self.B[2][0]==self.B[1][1]==self.B[0][2]!=0:
#             return self.B[2][0]
#         if self.get_open_spots()==[]:
#             return 0
#         return -1

#     def print_board(self):
#         chars = ['-','X','O']
#         for r in range(3):
#             for c in range(3):
#                 print(chars[self.B[r][c]], end=' ')
#             print()


# game = tic_tac_toe()
# while game.check_for_winner()==-1:
#     game.print_board()
#     r,c = map(int, input('Enter row,col, player ' + str(game.player) + ': ').split(","))
#     game.make_move(r,c)

# game.print_board()
# x = game.check_for_winner()
# if x==0:
#     print("It's a draw.")
# else:
#     print('Player', x, 'wins!')

# from tkinter import *

# def calculate():
#     temp=int(entry.get())
#     temp=9/5*temp+32
#     output_label.configure(text='Converted {:.1f}'.format(temp))
#     entry.delete(0,END)
    
# root=Tk()
# message_label=Label(text='Enter a temperature:', font=('Verdana', 16))
# output_label=Label(font=('Verdana', 16))
# entry=Entry(font=('Verdana',16), width=4)
# calc_button=Button(text='ok', font=('Verdana', 16), command=calculate)

# message_label.grid(row=0, column=0)
# entry.grid(row=0, column=1)
# calc_button.grid(row=0, column=2)
# output_label.grid(row=1, column=0, columnspan=3)

# mainloop()

# from tkinter import *

# alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

# def callback(x):
#     label.configure(text='Button {} clicked'.format(alphabet[x]))

# root = Tk()

# label = Label()
# label.grid(row=1, column=0, columnspan=26)

# buttons = [0] * 26  # create a list to hold 26 buttons
# for i in range(26):
#     buttons[i] = Button(text=alphabet[i],
#                         command=lambda x=i: callback(x))
#     buttons[i].grid(row=0, column=i)

# mainloop()


# from tkinter import *
# def callback():
#     global num_clicks
#     num_clicks=num_clicks+1
#     label.configure(text='clicked {} times'.format(num_clicks))
    
# num_clicks=0
# root=Tk()

# label=Label(text='Not clicked')
# button=Button(text='Click me', command=callback)

# label.grid(row=0, column=0)
# button.grid(row=1, column=0)

# mainloop()

# from tkinter import *

# def callback(r, c):
#     global player
#     if player == 'X' and states[r][c] == 0 and stop_game == False:
#         b[r][c].configure(text='X', fg='blue', bg='white')
#         states[r][c] = 'X'
#         player = 'O'
#     if player == 'O' and states[r][c] == 0 and stop_game == False:
#         b[r][c].configure(text='O', fg='orange', bg='black')
#         states[r][c] = 'O'
#         player = 'X'
#     check_for_winner()

# def check_for_winner():
#     global stop_game
#     for i in range(3):
#         if states[i][0] == states[i][1] == states[i][2] != 0:
#             b[i][0].configure(bg='grey')
#             b[i][1].configure(bg='grey')
#             b[i][2].configure(bg='grey')
#             stop_game = True
#     for i in range(3):
#         if states[0][i] == states[1][i] == states[2][i] != 0:
#             b[0][i].configure(bg='grey')
#             b[1][i].configure(bg='grey')
#             b[2][i].configure(bg='grey')
#             stop_game = True
#     if states[0][0] == states[1][1] == states[2][2] != 0:
#         b[0][0].configure(bg='grey')
#         b[1][1].configure(bg='grey')
#         b[2][2].configure(bg='grey')
#         stop_game = True
#     if states[2][0] == states[1][1] == states[0][2] != 0:
#         b[2][0].configure(bg='grey')
#         b[1][1].configure(bg='grey')
#         b[0][2].configure(bg='grey')
#         stop_game = True

# root = Tk()

# b = [[0, 0, 0],
#      [0, 0, 0],
#      [0, 0, 0]]

# states = [[0, 0, 0],
#           [0, 0, 0],
#           [0, 0, 0]]

# for i in range(3):
#     for j in range(3):
#         b[i][j] = Button(
#             font=('Verdana', 56),
#             width=3,
#             bg='yellow',
#             command=lambda r=i, c=j: callback(r, c)
#         )
#         b[i][j].grid(row=i, column=j)

# player = 'X'
# stop_game = False

# mainloop()


# class human:
#     def __init__(self, name, age):
#         self.name=name
#         self.age=age
        
        
# abdullahi=human(name='abdullahi', age=15)
# ahmad=human(name='ahmad', age=20)
# print(abdullahi.name)
# print(ahmad.name)


# class animal:
#     def __init__(self, animalType, age):
#         self.animalType=animalType
#         self.age=age
        
#     def talk(self, sound):
#         print(sound)

# dog=animal(animalType="duck", age=5)
# cat=animal(animalType="Cat", age='6')
# bashir=human(name='Bashir', age=45)
# print(bashir.name)
# dog.talk("bark!")
# cat.talk('meow!')


# class higherInstution:
#     def __init__(self, university, polytechnic):
#         self.university=university
#         self.polytechnic=polytechnic
#     def location(self):
#         if self.university=="university of ilorin":
#             print('This university is located in Ilorin')
#         else:
#             print('This is not a University')
                
# unilorin=higherInstution(university='university of ilorin', polytechnic='yabaleft')
# unilorin.location()


# from tkinter import *

# def callback(event):
#     print(event.keysy)
# root=Tk()
# root.bind('<Key>', callback)

# mainloop()


# from tkinter import *  
 
# def callback(event):
#     global move
#     if event.keysym=='Right':
#         move+=1
#     elif event.keysym=='Left':
#         move-=1
#     canvas.coords(rect,50+move,50,100+move,100)
    
# root=Tk()
# root.bind('<Key>', callback)
# canvas=Canvas(width=200, height=200)
# canvas.grid(row=0, column=0)
# rect=canvas.create_rectangle(50,50,100,100, fill='blue')
# move=0

# mainloop()


# from tkinter import *


# def mouse_motion_event(event):
#     label.configure(text='({}, {})'
#                     .format(event.x, event.y))


# def wheel_event(event):
#     global x1, x2, y1, y2
#     if event.delta > 0:
#         diff = 1
#     elif event.delta < 0:
#         diff = -1
#     x1 += diff
#     x2 -= diff
#     y1 += diff
#     y2 -= diff
#     canvas.coords(rect, x1, y1, x2, y2)


# def b1_event(event):
#     global color
#     if not b1_drag:
#         color = 'Red' if color == 'Blue' else 'Blue'
#         canvas.itemconfigure(rect, fill=color)


# def b1_motion_event(event):
#     global b1_drag, x1, x2, y1, y2, mouse_x, mouse_y
#     x = event.x
#     y = event.y
#     if not b1_drag:
#         mouse_x = x
#         mouse_y = y
#         b1_drag = True
#         return
#     x1 += (x - mouse_x)
#     x2 += (x - mouse_x)
#     y1 += (y - mouse_y)
#     y2 += (y - mouse_y)
#     canvas.coords(rect, x1, y1, x2, y2)
#     mouse_x = x
#     mouse_y = y


# def b1_release_event(event):
#     global b1_drag
#     b1_drag = False


# root = Tk()
# label = Label()
# canvas = Canvas(width=200, height=200)
# canvas.bind('<Motion>', mouse_motion_event)
# canvas.bind('<ButtonPress-1>', b1_event)
# canvas.bind('<B1-Motion>', b1_motion_event)
# canvas.bind('<ButtonRelease-1>', b1_release_event)
# canvas.bind('<MouseWheel>', wheel_event)
# canvas.focus_set()
# canvas.grid(row=0, column=0)
# label.grid(row=1, column=0)

# mouse_x = 0
# mouse_y = 0
# b1_drag = False

# x1 = y1 = 50
# x2 = y2 = 100
# color = 'blue'
# rect = canvas.create_rectangle(x1, y1, x2, y2, fill=color)

# mainloop()


from tkinter import *
from tkinter.filedialog import *
from tkinter.scrolledtext import ScrolledText

root = Tk()
textbox = ScrolledText()
textbox.grid()

filename = askopenfilename(initialdir='c:\\python31\\',
                           filetypes=[('Text files', '*.txt'),
                                      ('All files', '*')])

s = open(filename).read()
textbox.insert(1.0, s)

mainloop()