from pytesseract import*
import cv2 
import numpy as np

def extract_text(file_path, file_name):
    # Extracts text from images by deloying machine learning algorithm from pytesseract
    # First processes the image by converting to grayscale, cropping and then extracting the text from the image
    # Saves the processed image with the extracted text on top of bounding boxes of the located text locations into the processed_images/* directory
    # Returns the file path of the processed image 

    # Load image
    img = cv2.imread(file_path)
        
    # Convert to grayscale
    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Apply threshold to get crop document based on surrounding black frame
    threshold = cv2.adaptiveThreshold(img,255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 2)
    
    # Crop image using adaptive threshold
    contours = cv2.findContours(threshold, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]
    if contours:
        x,y,w,h = cv2.boundingRect(max(contours, key=cv2.contourArea))
        img = img[y:y+h, x:x+w]            
        
    # Define configuration for pytesseract OCR model
    custom_config = r'--psm 6'
    try:
        results = pytesseract.image_to_data(img, config=custom_config, output_type=Output.DICT) 
    except:
        print("Manually Cropping")
        
        og_w, og_h = img.shape[:2]
        c_w, c_h = og_w, 1200 # Based off fixed location of scanner board frame
        
        y_s = (og_h - c_h) // 2
        
        img = img[y_s:y_s+c_h, og_w+450:og_w-250]
        results = pytesseract.image_to_data(img, config=custom_config, output_type=Output.DICT) 

    final_txt = ""
    
    # Loop over each identified text location in results
    for i in range(0, len(results["text"])): 
          
        # Extract bounding box coordinates for each detected text location
        x = results["left"][i] 
        y = results["top"][i] 
        w = results["width"][i] 
        h = results["height"][i] 
           
        text = results["text"][i] 
        confidence_interval = int(results["conf"][i]) 
          
        # Filter weak indentified text locations via confidence interval
        if confidence_interval > 80: 
              
            # Output in terinal
            print(f"Confidence: {confidence_interval}") 
            print(f"Text: {text}")
            
            # Append text
            final_txt += text + " "
            
            # Plaee extracted text on processed image 
            text = "".join(text).strip() 
            cv2.rectangle(img, 
                          (x, y), 
                          (x + w, y + h), 
                          (0, 0, 255), 2) 
            cv2.putText(img, 
                        text, 
                        (x, y - 10),  
                        cv2.FONT_HERSHEY_SIMPLEX, 
                        1.2, (0, 255, 255), 3) 
    
    # Save processed image 
    cv2.imwrite(f"processed_images/processed_{file_name}", img)
    
    return final_txt.strip()