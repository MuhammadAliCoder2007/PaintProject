"""
Paint Program

This program implements a simple paint application using the Pygame library.
Users can draw, erase, and use various tools on a canvas, as well as choose colors.

Author: Muhammad Ali
Date: 14 November 2023

Information:
- Left-click to use the selected tool on the canvas.
- Right-click on color palette to reset the color to black.
- Go through size chart in the corner to select size for the brush.
- Use the color picker to select a color.
- Right click on rectangle, circle, oval button to get it filled
- Click on undo to undo
- Click on red o to redo
- white textbox on the side displays the description about the tools
- red text on the side displays the textbox
- You can choose the thickness of your stroke by clicking number on the side
-
"""
#Important necesary imports
from pygame import *
from random import *
from math import *
from tkinter import *
from tkinter import filedialog
import os

#I got this undo redo thing from online, I kind of understand most part of it, but in the end when it use .topleft type of thngs I don't understand
#I just did it for my self exploration and satisfaction
undo_list = []
redo_list = []
#Creates a Tkinter root window and hides
root = Tk()
root.withdraw()

#naming commonly used colors
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0,191,255)
WHITE = (255,255,255)
BLACK = (0,0,0)
GREY  = (105,105,105)
SILVER = (192,192,192)
ORANGE = (255,127,80)

#setting tool as a default of pencil
tool = "pencil"


#draws undo rect and display images
undoRect= Rect(200,0,50,50)
redoRect= Rect(275,0,50,50)
undo = image.load("undo.png")
undo = transform.scale(undo, (50,50))
redo = image.load("redo.png")
redo = transform.scale(redo, (50,50))


screen = display.set_mode((1400,800))   #making the screen


font.init()   #importing the font
Font = font.SysFont("InkFree", 30)  #setting the font for the text that appears on the side
#all the texts that are on the side
text = ["Pencil: Basic drawing \ntool that allows users to \ndraw freehand lines.",
        "Brush: Similar to the \npencil but with a softer \nand broader stroke.",
        "Spray Paint: The spray \npaint tool sprays pixels \nonto the canvas in a \nrandomized manner, \ncreating a textured and \ndispersed pattern.",
        "Eraser: Erases parts of \nthe image to make it \ntransparent or reveal \nthe background.",
        "Line: Draws a straight \nline between two points.",
        "Rectangle: Draws a \nrectangular shape. It \nmust be outlined because \nof the left click. Right \nclick if you want it \nfilled.",
        "Filled Rectangle: Similar \nto the rectangle tool but \ndraws a filled rectangle.",
        "Circle: Draws a circular \nshape. It must be \noutlined because of the \nleft click. Right click if \nyou want it filled.",
        "Filled Circle: Similar to \nthe circle tool but draws \na filled circle.",
        "Oval: Draws an elliptical \nshape. It must be \noutlined because of the \nleft click. Right click if \nyou want it filled.",
        "Filled Oval: Similar to \nthe oval tool but draws \na filled oval.",
        "Color Picker: Allows users \nto select a color. Right \nclick if you want to \nchange it to black.",
        "Custom Stamps: Stamps \nfeaturing different \ncharacters that you \ncan place on the canvas.",
        "Thickness: You can choose \nthickness of different \nelements except few.",
        "Clear: It clears \neverything drawn on the \ncanvas.",
        "Paint Bucket: You can \nclick on the button and it \nwill fill the canvas from \nthe color that is chosen \nin the color picker."]
textRec = Rect(0,300,325,250)  #initizaling text rectangele on the side


titleRect= Rect(0,75,325,200)   #making the rectangle for the title
Font2 = font.SysFont("Garamond", 90)   #Setting the font for the title
title = ["KID's \nPAINT"]   #title

#making rectnagles for them to be butttons
colorRect = Rect(0,600,200,200)
color2Rect = Rect(225,600,100,200)
clearRect = Rect(1340,12.5,50,50)
paintbucketRect = Rect(1280,12.5,50,50)
pencilRect = Rect(450,75,75,75)
brushRect = Rect(450,160,75,75)
sprayPRect = Rect(450,245,75,75)
eraserRect = Rect(450,330,75,75)
lineRect = Rect(450,415,75,75)
rectRect = Rect(450,500,75,75)
circleRect = Rect(450,585,75,75)
ovalRect = Rect(450,670,75,75)
kungfooRect = Rect(550,12.5,50,50)
tigressRect = Rect(625,12.5,50,50)
shifuRect = Rect(700,12.5,50,50)
mantisRect = Rect(775,12.5,50,50)
craneRect = Rect(850,12.5,50,50)
viperRect = Rect(925,12.5,50,50)
monkeyRect = Rect(1000,12.5,50,50)
dragon_warriorsRect = Rect(1075,12.5,50,50)

#rectangle buttons for open and save button
openRect = Rect(15,12.5,50,50)
saveRect = Rect(75,12.5,50,50)

#all the rectangles and pictures for size tool (thickness)
sizeRect = Rect(1362.5,75,25,300)
size = image.load("size.png")
size = transform.scale(size, (25,50))
size1Rect = Rect(1362.5,125,25,50)
size1 = image.load("size1.png")
size1 = transform.scale(size1, (25,50))
size2Rect = Rect(1362.5,175,25,50)
size2 = image.load("size2.png")
size2 = transform.scale(size2, (25,50))
size3Rect = Rect(1362.5,225,25,50)
size3 = image.load("size3.png")
size3 = transform.scale(size3, (25,50))
size4Rect = Rect(1362.5,275,25,50)
size4 = image.load("size4.png")
size4 = transform.scale(size4, (25,50))
size5Rect = Rect(1362.5,325,25,50)
size5 = image.load("size5.png")
size5 = transform.scale(size5, (25,50))


#making canvas
canvas = Rect(550,75,800,700)

#loading the background image
background = image.load("background.jpg")
background = transform.scale(background, (1400,800))

#loading images for stamps
kungfoo = image.load("kungfoo.jpg")
kungfoo = transform.scale(kungfoo, (150,150))
tigress = image.load("tigress.png")
tigress = transform.scale(tigress, (300,300))
shifu = image.load("shifu.png")
shifu = transform.scale(shifu, (150,150))
mantis = image.load("mantis.png")
mantis = transform.scale(mantis, (150,150))
crane = image.load("crane.png")
crane = transform.scale(crane, (200,200))
viper = image.load("viper.png")
viper = transform.scale(viper, (200,200))
monkey = image.load("monkey.png")
monkey = transform.scale(monkey, (200,200))
dragon_warriors = image.load("dragon_warriors.png")
dragon_warriors = transform.scale(dragon_warriors, (350,250))


#loading images for them to displayed on the button of stamps
kungfoo2 = image.load("kungfoo.jpg")
kungfoo2 = transform.scale(kungfoo2, (50,50))
tigress2 = image.load("tigress.png")
tigress2 = transform.scale(tigress2, (50,50))
shifu2 = image.load("shifu.png")
shifu2 = transform.scale(shifu2, (50,50))
mantis2 = image.load("mantis.png")
mantis2 = transform.scale(mantis2, (50,50))
crane2 = image.load("crane.png")
crane2 = transform.scale(crane2, (50,50))
viper2 = image.load("viper.png")
viper2 = transform.scale(viper2, (50,50))
monkey2 = image.load("monkey.png")
monkey2 = transform.scale(monkey2, (50,50))
dragon_warriors2 = image.load("dragon_warriors.png")
dragon_warriors2 = transform.scale(dragon_warriors2, (50,50))

#loading images for basic tools
clear = image.load("clear.png")
clear = transform.scale(clear, (50,50))
paint_bucket = image.load("paint_bucket.png")
paint_bucket = transform.scale(paint_bucket, (50,50))
pencil = image.load("pencil.png")
pencil = transform.scale(pencil, (75,75))
eraser = image.load("eraser.png")
eraser = transform.scale(eraser, (75,75))
color_wheel = image.load("color_wheel.png")
color_wheel = transform.scale(color_wheel, (200,200))

brush = image.load("brush.png")
brush = transform.scale(brush, (75,75))
spray_paint = image.load("spray_paint.png")
spray_paint = transform.scale(spray_paint, (75,75))
line = image.load("line.png")
line = transform.scale(line, (75,75))
rect = image.load("rect.png")
rect = transform.scale(rect, (75,75))
circle = image.load("circle.png")
circle = transform.scale(circle, (75,75))
oval = image.load("oval.jpg")
oval = transform.scale(oval, (75,75))

#loading images for open and save buttons
open = image.load("open.png")
open = transform.scale(open, (49,49))
save = image.load("save.png")
save = transform.scale(save, (49,49))





screen.blit(background,(0,0))  #inputting background
draw.rect(screen,(255,255,255),canvas)  #drawing canvas

c=(0)  #setting c as a defult color of black


def display_text(surface, text, pos, font, color):   #got the function online for displaying text on the next line
    collection = [word.split(' ') for word in text.splitlines()]
    space = font.size(' ')[0]
    x,y = pos
    for lines in collection:
        for words in lines:
            word_surface = font.render(words, True, color)
            word_width , word_height = word_surface.get_size()
            if x + word_width >= 800:
                x = pos[0]
                y += word_height
            surface.blit(word_surface, (x,y))
            x += word_width + space
        x = pos[0]
        y += word_height


#doing all the title stuff, drawing a background rect,displaying text and etc
draw.rect(screen,RED,titleRect)
display_text(screen, title[0], (5, 75), Font2, (255,255,0))



thickness = 3  #setting thickness to the default of 3
draw.rect(screen, WHITE,clearRect) #drawing clear rectangle
draw.rect(screen, WHITE,paintbucketRect) #drawing paintbucket rectangle
running = True
#drawing rect for open and save
draw.rect(screen,(0),openRect,2)
draw.rect(screen,(0),saveRect,2)
draw.rect(screen,WHITE,textRec)
while running:
    for evt in event.get():
        if evt.type == MOUSEBUTTONDOWN:
            back = screen.copy()  #draws a new screen, helpful for stamps
            lmx,lmy = mouse.get_pos()    #creates intial positions, when mouse is pressed, useful for tools like line, rect, circle
            rmx,rmy = mouse.get_pos()
            cmx,cmy = mouse.get_pos()
        if evt.type == QUIT:
            running = False


    mx, my = mouse.get_pos()

    mb = mouse.get_pressed()


# all the save button and open button work
    if mb[0]:
        if openRect.collidepoint(mx,my): #if left clicks on open Rect
            try:
                #asks the user to select a picture with a dialog
                result = filedialog.askopenfilename(filetypes=[("Picture files", "*.png;*.jpg")])
                userImage = os.path.abspath(result) #gets the path for the file
                print(userImage)
                image = image.load(userImage) #loads the image
                screen.set_clip(canvas)
                screen.blit(image, (650, 175))  #displays it
            except:
                pass


        elif saveRect.collidepoint(mx,my):

            saved = screen.subsurface(canvas) #copies the canvas surface
            result = filedialog.asksaveasfilename()  
            print(result)
            image.save(saved, result + ".png")  #saves it



    #drawing undo redo rectangles
    draw.rect(screen,WHITE,undoRect)
    draw.rect(screen,WHITE,redoRect)
    screen.blit(undo,(200,0))
    screen.blit(redo,(275,0))

    #all the size(thickness) stuff
    draw.rect(screen,WHITE,sizeRect)
    screen.blit(size,(1362.5,75))

    draw.rect(screen,WHITE,size1Rect)
    screen.blit(size1,(1362.5,125))
    screen.blit(size2,(1362.5,175))
    screen.blit(size3,(1362.5,225))
    screen.blit(size4,(1362.5,275))
    screen.blit(size5,(1362.5,325))


    if size1Rect.collidepoint(mx,my) and mb[0]:  #if the user presses #1 on the side, it makes the thickness 1 and so on
        thickness = 1
    if size2Rect.collidepoint(mx,my) and mb[0]:
        thickness = 2
    if size3Rect.collidepoint(mx,my) and mb[0]:
        thickness = 3
    if size4Rect.collidepoint(mx,my) and mb[0]:
        thickness = 4
    if size5Rect.collidepoint(mx,my) and mb[0]:
        thickness = 5

    if sizeRect.collidepoint(mx,my) and mb[0]:  #displaying description text on the side
        screen.set_clip(textRec)
        draw.rect(screen,WHITE,textRec)
        display_text(screen, text[13], (5, 300), Font, BLACK)



    if colorRect.collidepoint(mx,my) and mb[0]:  #color palette stuff
        screen.set_clip(textRec)
        draw.rect(screen,WHITE,textRec)
        display_text(screen, text[11], (5, 300), Font, BLACK)
        c = screen.get_at((mx,my))  #if mb[0], it get the screen color


    elif colorRect.collidepoint(mx,my) and mb[2]:  #if the user right clicks, it sets color to black again
        c=0

    #color preview tab
    draw.rect(screen,c,color2Rect)




    if clearRect.collidepoint(mx,my):  #if the mouse hovers over the clear tab, it turns into blue
        draw.rect(screen,BLUE,clearRect)
        if mb[0]:
             #all the text stuff
            draw.rect(screen,WHITE,textRec) #drawing rectangle over again, cuz if u don't do it text kept displaying over other text
            display_text(screen, text[14], (5, 300), Font, BLACK)
            tool = "clear"  #setting the tool name when the button is clicked
            undo_list.append(screen.subsurface(canvas).copy())
    else:
        draw.rect(screen,WHITE,clearRect)  #when mouse is not clicked, sets the rect as white

    if paintbucketRect.collidepoint(mx,my):
        draw.rect(screen,BLUE,paintbucketRect)
        if mb[0]:
            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[15], (5, 300), Font, BLACK)
            tool = "paint_bucket"
            undo_list.append(screen.subsurface(canvas).copy())

    else:
        draw.rect(screen,WHITE,paintbucketRect)

    if pencilRect.collidepoint(mx,my):   #check when it hovers over it
        draw.rect(screen,BLUE,pencilRect)  #make the rect blue when hover over it
        if mb[0]: #when the mouse clicks
            draw.rect(screen,WHITE,textRec) #drawing textrec over again so the text doesnt display over each other
            display_text(screen, text[0], (5, 300), Font, BLACK)    #displaying text from the list
            tool = "pencil"
            undo_list.append(screen.subsurface(canvas).copy())  # keep the record of the screen and append to the undo list


    else:
        draw.rect(screen,WHITE,pencilRect)

    if brushRect.collidepoint(mx,my):
        draw.rect(screen,BLUE,brushRect)
        if mb[0]:
            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[1], (5, 300), Font, BLACK)
            tool = "brush"
            undo_list.append(screen.subsurface(canvas).copy())


    else:
        draw.rect(screen,WHITE,brushRect)

    if sprayPRect.collidepoint(mx,my):
        draw.rect(screen,BLUE,sprayPRect)
        if mb[0]:

            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[2], (5, 300), Font, BLACK)
            tool = "spray_paint"
            undo_list.append(screen.subsurface(canvas).copy())
    else:
        draw.rect(screen,WHITE,sprayPRect)

    if eraserRect.collidepoint(mx,my):
        draw.rect(screen,BLUE,eraserRect)
        if mb[0]:
            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[3], (5, 300), Font, BLACK)
            tool = "eraser"
            undo_list.append(screen.subsurface(canvas).copy())

    else:
        draw.rect(screen,WHITE,eraserRect)

    if lineRect.collidepoint(mx,my):
        draw.rect(screen,BLUE,lineRect)
        if mb[0]:

            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[4], (5, 300), Font, BLACK)
            tool = "line"
            undo_list.append(screen.subsurface(canvas).copy())
    else:
        draw.rect(screen,WHITE,lineRect)

    if rectRect.collidepoint(mx,my):
        draw.rect(screen,BLUE,rectRect)
        if mb[0]:

            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[5], (5, 300), Font, BLACK)
            tool = "rectangle"
            undo_list.append(screen.subsurface(canvas).copy())

    else:
        draw.rect(screen,WHITE,rectRect)

    if rectRect.collidepoint(mx,my):
        draw.rect(screen,BLUE,rectRect)
        if mb[2]:
            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[6], (5, 300), Font, BLACK)
            tool = "filled_rectangle"
            undo_list.append(screen.subsurface(canvas).copy())
    else:
        draw.rect(screen,WHITE,rectRect)

    if circleRect.collidepoint(mx,my):
        draw.rect(screen,BLUE,circleRect)
        if mb[0]:
            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[7], (5, 300), Font, BLACK)
            tool = "circle"
            undo_list.append(screen.subsurface(canvas).copy())
        if mb[2]:

            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[8], (5, 300), Font, BLACK)
            tool = "filled_circle"
            undo_list.append(screen.subsurface(canvas).copy())
    else:
        draw.rect(screen,WHITE,circleRect)



    if ovalRect.collidepoint(mx,my):
        draw.rect(screen,BLUE,ovalRect)
        if mb[0]:
            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[9], (5, 300), Font, BLACK)
            tool = "oval"
            undo_list.append(screen.subsurface(canvas).copy())
        if mb[2]:
            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[10], (5, 300), Font, BLACK)
            tool = "filled_oval"
            undo_list.append(screen.subsurface(canvas).copy())

    else:
        draw.rect(screen,WHITE,ovalRect)

    if kungfooRect.collidepoint(mx,my):
        draw.rect(screen,BLUE,kungfooRect)
        if mb[0]:
            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[12], (5, 300), Font, BLACK)
            tool = "kungfoo"
            undo_list.append(screen.subsurface(canvas).copy())

    else:
            draw.rect(screen,WHITE,kungfooRect)

    if tigressRect.collidepoint(mx,my):
        draw.rect(screen,BLUE,tigressRect)
        if mb[0]:
            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[12], (5, 300), Font, BLACK)
            tool = "tigress"
            undo_list.append(screen.subsurface(canvas).copy())

    else:
        draw.rect(screen,WHITE,tigressRect)

    if shifuRect.collidepoint(mx,my):
        draw.rect(screen,BLUE,shifuRect)
        if mb[0]:
            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[12], (5, 300), Font, BLACK)
            tool = "shifu"
            undo_list.append(screen.subsurface(canvas).copy())

    else:
        draw.rect(screen,WHITE,shifuRect)

    if mantisRect.collidepoint(mx,my):
        draw.rect(screen,BLUE,mantisRect)
        if mb[0]:
            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[12], (5, 300), Font, BLACK)
            tool = "mantis"
            undo_list.append(screen.subsurface(canvas).copy())

    else:
        draw.rect(screen,WHITE,mantisRect)

    if craneRect.collidepoint(mx,my):
        draw.rect(screen,BLUE,craneRect)
        if mb[0]:
            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[12], (5, 300), Font, BLACK)
            tool = "crane"
            undo_list.append(screen.subsurface(canvas).copy())

    else:
        draw.rect(screen,WHITE,craneRect)

    if viperRect.collidepoint(mx,my):
        draw.rect(screen,BLUE,viperRect)
        if mb[0]:
            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[12], (5, 300), Font, BLACK)
            tool = "viper"
            undo_list.append(screen.subsurface(canvas).copy())

    else:
        draw.rect(screen,WHITE,viperRect)

    if monkeyRect.collidepoint(mx,my):
        draw.rect(screen,BLUE,monkeyRect)
        if mb[0]:
            draw.rect(screen,WHITE,textRec)
            display_text(screen, text[12], (5, 300), Font, BLACK)
            tool = "monkey"
            undo_list.append(screen.subsurface(canvas).copy())

    else:
        draw.rect(screen,WHITE,monkeyRect)

    if dragon_warriorsRect.collidepoint(mx,my):
            if mb[0]:
                draw.rect(screen,WHITE,textRec)
                display_text(screen, text[12], (5, 300), Font, BLACK)
                tool = "dragon_warriors"
                undo_list.append(screen.subsurface(canvas).copy())
    else:
         draw.rect(screen,WHITE,dragon_warriorsRect)



    if canvas.collidepoint(mx,my) and mb[0]:   #when the mouse is on canvas, and mb[0] it hides the mouse
        mouse.set_visible(False)
    else:
        mouse.set_visible(True)

    if (tool == "clear"):
        draw.rect(screen,GREY,clearRect)  #when the tool is selected it makes it grey
        #set the clip of canvad, and clears everything from the canvas
        screen.set_clip(canvas)
        screen.fill(WHITE)

    if (tool == "paint_bucket"):
        draw.rect(screen,GREY,paintbucketRect)
        #set the clip of canvas, and fills the color which selected on the color palette
        screen.set_clip(canvas)
        screen.fill(c)

    if (tool == "pencil"):
        draw.rect(screen,GREY,pencilRect)   #makes the rect grey when tool has been selected
        if (mb[0]) and (canvas.collidepoint(mx,my)):    #when the mouse is clicked and mouse is on the canvas
            #sets the clip of the canvas, and works for the position of omx to mx, resulting into a pencil
            screen.set_clip(canvas)
            draw.line(screen,(c),(omx,omy),(mx,my),3)
            undo_list.append(screen.subsurface(canvas).copy())  #keeps the record of the work on the screen, and appends it to the undo list

    if (tool == "eraser"):
        draw.rect(screen,GREY,eraserRect)
        if (mb[0]) and (canvas.collidepoint(mx,my)):
            screen.set_clip(canvas)
            #works as eraser in a circular positon
            draw.circle(screen,WHITE,(mx,my),(thickness))  #thickness is the thickness chosen on the side

    if (tool == "brush"):
        draw.rect(screen,GREY,brushRect)
        if (mb[0]) and (canvas.collidepoint(mx,my)):
            screen.set_clip(canvas)
            #draws a brush till the distance  between omx,omy
            d=max(1,dist((omx,omy),(mx,my)))
            sx=(mx-omx)/d
            sy=(my-omy)/d
            for i in range(int(d)):
                draw.circle(screen,c,(omx+sx*i,omy+sy*i),thickness)

    if (tool == "spray_paint"):
        draw.rect(screen,GREY,sprayPRect)
        if (mb[0]) and (canvas.collidepoint(mx,my)):
            screen.set_clip(canvas)
            #spray paint, by this code i tried making it circle when the mouse is one position, but it didn't work and I was already tired so i just left it like this
            r = dist((mx,my),(mx+20,my-+20))
            x = randint(mx-20,mx+20)
            y = randint(my-20,my+20)
            if r < 40:
                draw.circle(screen,c,(x,y),1)


    if (tool == "line"):
        draw.rect(screen,GREY,lineRect)
        if (mb[0]) and (canvas.collidepoint(mx,my)):
            screen.set_clip(canvas)
            screen.blit(back, (0,0))
            # draws from the (lmx,lmy) intiniatl postion of the mosue and till mx,my, works as al line
            draw.line(screen,c,(lmx,lmy),(mx,my),thickness)

    if (tool == "rectangle"):
        draw.rect(screen,GREY,rectRect)
        if (mb[0]) and (canvas.collidepoint(mx,my)):
            screen.set_clip(canvas)
            screen.blit(back,(0,0))
            #checks the mouse coordinates and draws the rectangle according to that corrdinate
            if mx>rmx and my>rmy:
                draw.rect(screen,c,(rmx,rmy,mx-rmx,my-rmy),thickness)
            elif mx<rmx and my<rmy:
                draw.rect(screen, c, (mx,my,rmx-mx,rmy-my), thickness)
            elif mx<rmx and my>rmy:
                draw.rect(screen, c, (mx,rmy,rmx-mx,my-rmy), thickness)
            else:
                draw.rect(screen, c, (rmx,my,mx-rmx,rmy-my), thickness)

    if (tool == "filled_rectangle"):
        draw.rect(screen,SILVER,rectRect)
        if (mb[0]) and (canvas.collidepoint(mx,my)):
            screen.set_clip(canvas)
            screen.blit(back,(0,0))
            if mx>rmx and my>rmy:
                draw.rect(screen,c,(rmx,rmy,mx-rmx,my-rmy))
            elif mx<rmx and my<rmy:
                draw.rect(screen, c, (mx,my,rmx-mx,rmy-my))
            elif mx<rmx and my>rmy:
                draw.rect(screen, c, (mx,rmy,rmx-mx,my-rmy))
            else:
                draw.rect(screen, c, (rmx,my,mx-rmx,rmy-my))

    if (tool == "circle"):
        draw.rect(screen,GREY,circleRect)
        if (mb[0]) and (canvas.collidepoint(mx,my)):
            screen.set_clip(canvas)
            screen.blit(back, (0,0))
            #gets the distance from cmx,cmy and mx,my and sets the radius of the circle to that
            r = dist((cmx,cmy),(mx,my))
            draw.circle(screen, c, (cmx, cmy), r, thickness)

    if (tool == "filled_circle"):
            draw.rect(screen,SILVER,circleRect)
            if (mb[0]) and (canvas.collidepoint(mx,my)):
                screen.set_clip(canvas)
                screen.blit(back, (0,0))
                #same thing as a cricle but filled
                r = dist((cmx,cmy),(mx,my))
                draw.circle(screen, c, (cmx, cmy), r)

    if (tool == "oval"):
            draw.rect(screen,GREY,ovalRect)
            if (mb[0]) and (canvas.collidepoint(mx,my)):
                screen.set_clip(canvas)
                screen.blit(back, (0,0))
                # draws an ellipse, follows the same pattern as rect
                if (mx>cmx and my>cmy):
                    draw.ellipse(screen, c, (cmx, cmy,mx-cmx,my-cmy),thickness)
                elif mx<cmx and my<cmy:
                    draw.ellipse(screen, c, (mx,my,cmx-mx,cmy-my),thickness)
                elif mx<cmx and my>cmy:
                    draw.ellipse(screen, c, (mx,cmy,cmx-mx,my-cmy),thickness)
                else:
                    draw.ellipse(screen, c, (cmx,my,mx-cmx,cmy-my),thickness)

    if (tool == "filled_oval"):
        draw.rect(screen,SILVER,ovalRect)
        if (mb[0]) and (canvas.collidepoint(mx,my)):
            screen.set_clip(canvas)
            screen.blit(back, (0,0))
            #draws a filled ellipse, follows the same pattern as rect
            if (mx>cmx and my>cmy):
                draw.ellipse(screen, c, (cmx, cmy,mx-cmx,my-cmy))
            elif mx<cmx and my<cmy:
                draw.ellipse(screen, c, (mx,my,cmx-mx,cmy-my))
            elif mx<cmx and my>cmy:
                draw.ellipse(screen, c, (mx,cmy,cmx-mx,my-cmy))
            else:
                draw.ellipse(screen, c, (cmx,my,mx-cmx,cmy-my))

    if (tool == "kungfoo"): #checks which type of stamp it is
        draw.rect(screen,GREY,kungfooRect)
        if (mb[0]) and (canvas.collidepoint(mx,my)):
            screen.set_clip(canvas)
            screen.blit(back, (0,0))
            #brings the image of kungfoo(stamp) to the canavs
            screen.blit(kungfoo, (mx-75,my-75)) #bring mouse postion to the middle of the stamp

    if (tool == "tigress"):
        draw.rect(screen,GREY,tigressRect)
        if (mb[0]) and (canvas.collidepoint(mx,my)):
            screen.set_clip(canvas)
            screen.blit(back, (0,0))
            screen.blit(tigress, (mx-150,my-150))

    if (tool == "shifu"):
        draw.rect(screen,GREY,shifuRect)
        if (mb[0]) and (canvas.collidepoint(mx,my)):
            screen.set_clip(canvas)
            screen.blit(back, (0,0))
            screen.blit(shifu, (mx-75,my-75))

    if (tool == "mantis"):
        draw.rect(screen,GREY,mantisRect)
        if (mb[0]) and (canvas.collidepoint(mx,my)):
            screen.set_clip(canvas)
            screen.blit(back, (0,0))
            screen.blit(mantis, (mx-75,my-75))

    if (tool == "crane"):
        draw.rect(screen,GREY,craneRect)
        if (mb[0]) and (canvas.collidepoint(mx,my)):
            screen.set_clip(canvas)
            screen.blit(back, (0,0))
            screen.blit(crane, (mx-100,my-100))

    if (tool == "viper"):
        draw.rect(screen,GREY,viperRect)
        if (mb[0]) and (canvas.collidepoint(mx,my)):
            screen.set_clip(canvas)
            screen.blit(back, (0,0))
            screen.blit(viper, (mx-100,my-100))

    if (tool == "monkey"):
        draw.rect(screen,GREY,monkeyRect)
        if  (mb[0]) and (canvas.collidepoint(mx,my)):
            screen.set_clip(canvas)
            screen.blit(back, (0,0))
            screen.blit(monkey, (mx-100,my-100))

    if (tool == "dragon_warriors") and (mb[0]) and (canvas.collidepoint(mx,my)):
        screen.set_clip(canvas)
        screen.blit(back, (0,0))
        screen.blit(dragon_warriors, (mx-175,my-125))

    screen.set_clip(None)



    #draws the rect for open and save and pictures too
    draw.rect(screen,WHITE,(16,13.5,48,48))
    screen.blit(open,(15,12.5))
    draw.rect(screen,WHITE,(76,13.5,48,48))
    screen.blit(save,(75,12.5))

    #displays all the necessary images for the button
    screen.blit(color_wheel,(0,600))
    screen.blit(clear,(1340,12.5))
    screen.blit(paint_bucket,(1280,12.5))
    screen.blit(pencil,(450,75))
    screen.blit(brush,(450,160))
    screen.blit(spray_paint,(450,245))
    screen.blit(eraser,(450,330))
    screen.blit(line,(450,415))
    screen.blit(rect,(450,500))
    screen.blit(circle,(450,585))
    screen.blit(oval,(450,670))

    #displays stamp images on the button
    screen.blit(kungfoo2,(550,12.5))
    screen.blit(tigress2,(625,12.5))
    screen.blit(shifu2,(700,12.5))
    screen.blit(mantis2,(775,12.5))
    screen.blit(crane2,(850,12.5))
    screen.blit(viper2,(925,12.5))
    screen.blit(monkey2,(1000,12.5))
    screen.blit(dragon_warriors2,(1075,12.5))

    #checks when undo button clicked
    if undoRect.collidepoint(mx, my) and mb[0]:
        if undo_list:
            redo_list.append(screen.subsurface(canvas).copy()) #stores what has been removed from the undo lis
            screen.blit(undo_list.pop(), canvas.topleft)    #removes the thing that was stored on the undo list

    if redoRect.collidepoint(mx, my) and mb[0]:
            if redo_list:
                undo_list.append(screen.subsurface(canvas).copy())  # Store the current state in undo stack
                screen.blit(redo_list.pop(), canvas.topleft)

    omx, omy = mx,my
    display.flip()

quit()