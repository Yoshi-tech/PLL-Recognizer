# Rubik's Cube PLL Recognizer (Early Prototype)

## Overview

This project is an **OpenCV-based prototype** for recognizing the **top-layer PLL (Permutation of the Last Layer) configuration** of a Rubik’s Cube. The system is currently able to:  

- Detect the cube in an image using contour detection.  
- Apply a **perspective transform** to extract the top face of the cube.  
- Split the top face into a **3×3 grid of sticker images**.  
- Draw **bounding boxes around each sticker** for visualization.  
- Extract the **average color (BGR)** of each sticker (though lighting may affect accuracy).

This prototype focuses only on **image processing** and lays the groundwork for later **color classification and PLL pattern recognition**.

---

## Current Features

1. **Cube Detection**
   - Uses Gaussian blur and Canny edge detection.  
   - Detects quadrilateral-like contours to locate the cube.  
   - Applies aspect ratio and area filtering to reduce false positives.  

2. **Perspective Transform**
   - Converts the detected cube face to a square top-down view.  

3. **Sticker Grid Extraction**
   - Divides the top face into 3×3 sticker regions.  
   - Draws red bounding boxes around each sticker for visualization.  

4. **Color Extraction**
   - Computes the average BGR value for each sticker.  
   - Currently requires decent lighting for meaningful color detection.  

---
### Output
<img width="303" height="332" alt="Firs_test" src="https://github.com/user-attachments/assets/c6d26205-b469-48f1-b5e9-4dfb87df8612" />

