import cv2
import pytesseract
from pytesseract import Output

# --- CONFIGURATION ---
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Aapka Image Path
image_path = r"C:\Users\Gopal\Desktop\gemini-bot\tesseractocr_project\WhatsApp Image 2026-01-05 at 16.02.12.jpeg"

# --- IMAGE LOADING ---
img = cv2.imread(image_path)

if img is None:
    print(f"Error: Image nahi mili! Path check karein.")
    exit()

print("Image load ho gayi. Scanning shuru...")

# --- PRE-PROCESSING ---
rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# --- DATA EXTRACTION ---
results = pytesseract.image_to_data(rgb_img, output_type=Output.DICT)
n_boxes = len(results['text'])

# Ek list banate hain jisme hum saara text jama karenge
found_text_list = []

for i in range(n_boxes):
    # Confidence check
    conf = int(results['conf'][i])
    
    if conf > 60:
        x, y, w, h = results['left'][i], results['top'][i], results['width'][i], results['height'][i]
        text = results['text'][i]
        
        # Sirf tabhi process karein agar text khali na ho
        if text.strip() != "":
            # List mein text add karna
            found_text_list.append(text)
            
            # Image par draw karna
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(img, text, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 
                        0.6, (0, 0, 255), 2)
            
            print(f"Detected: {text}")

# --- SAVING OUTPUT (Yeh naya part hai) ---

# 1. Processed Image Save karna
output_image_name = "output_result.jpg"
cv2.imwrite(output_image_name, img)
print(f"✅ Image save ho gayi: {output_image_name}")

# 2. Text File Save karna
output_text_name = "extracted_text.txt"
with open(output_text_name, "w", encoding="utf-8") as f:
    # List ko string mein convert karke save karna
    full_text = "\n".join(found_text_list)
    f.write(full_text)
print(f"✅ Text file save ho gayi: {output_text_name}")

# --- DISPLAY ---
cv2.imshow('Image OCR Result', img)
cv2.waitKey(0)
cv2.destroyAllWindows()