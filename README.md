# Roadmap of Code Repository for L1-G3's Braille Buddy System
### Group L1-G3
### SYSC 3010 
### Team Members
- Dania Mahmoud 
- Joseph Marques
- Sam Michael 
- Hamnah Qureshi 
- Varrahan Uthayan 
### TA: Albert Lin 

## What is the Braille Buddy?
Braille Buddy is a dual mode, real-time text-to-Braille converter. The Braille Buddy is composed of a Braille Board and Scanner Board subsystems. The Braille Board subsystem consists of a board with a layout of 2-by-3 pins connected to solenoids that raise and drop when a signal is sent to it. This rising and dropping of pins will form the translated Braille letters. The Scanner Board subsystem consists of a frame with a button on the bottom right of the frame, and a RPI’s LED matrix and camera hovering centrally over the frame. Once the user pushes the button to take a picture, the camera snaps a picture of the document which is then passed through a image-to-text ML algorithm that will then be converted to Braille and outputted on the Braille Board. The Braille Buddy's GUI interface enables users to upload files from their local computer and translate those to Braille in addition to taking images of physical documents they have via the Scanner Board. As mentionned above, the Braille Buddy is a dual-mode device, meaning that users can both read Braille and learn Braille. There is a learning mode where users can take tests composed of 10 questions, where a letter will be displayed on the Braille Board and the user must type in the correct letter into the GUI. All the user’s test scores are then saved into the database so that users can see their learning progression over time.  

## Instructions on How to Start Up the System
### Requirements
    - 3 RPIs
    - Scanner Board + it's RPI and circuitry
    - Braille Board + it's RPI and circuitry 
    - All RPIs be conntected to the same network 
    
### Database...

### Scanner Board
1. Open a terminal
2. Type the following command in the terminal: **cd Code/ScannerBoardRPI**
3. Type the following to run the main script that will allow the user to take images of their document via
   the push button: **python3 main.py**

### Braille Board
1. Open a terminal
2. Type the following command in the terminal: **cd Code/BrailleBoardRPI**
3. Type the following to run the main script that will allow the user to read braille: **python3 braille_rpi.py.py**


The user may now press the push button to snap a picture of their document placed in the scanner board.
This will trigger the image-to-text algorithm that will then be translated to Braille and sent 
matrix by matrix to the Braille Board's RPI.
