# Roadmap of Code Repository for L1-G3's Braille Buddy System

## Instructions on How to Start Up the System
### Requirements
    - xx RPIs
    - Scanner Board + it's RPI and circuitry
    - Braille Board + it's RPI and circuitry 
    - All RPIs be conntected to the same network 
    
### Database...

### Scanner Board
1. Open a terminal
2. Type the following command in the terminal: **cd Code/ScannerBoardRPI**
3. Type the following to run the main script that will allow the user to take images of heir document via
   the push button: **python3 main.py**

The user may now press the push button to snap a picture of their document placed in the scanner board.
This will trigger the image-to-text algorithm that will then be translated to Braille and sent 
matrix by matrix to the Braille Board's RPI.
