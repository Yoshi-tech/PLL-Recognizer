import cv2
import numpy as np
import capture

# ---------------------------
# 1. Get image
# ---------------------------
img= capture.get_image()  # image
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# ---------------------------
# 2. Blur + Canny edges
# ---------------------------
blur = cv2.GaussianBlur(img_gray, (5, 5), 0)
edges = cv2.Canny(blur, 50, 150)

# ---------------------------
# 3. Find contours
# ---------------------------
contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
contours = sorted(contours, key=cv2.contourArea, reverse=True)  # largest first

cube_contour = None
for cnt in contours:
    approx = cv2.approxPolyDP(cnt, 0.04 * cv2.arcLength(cnt, True), True)
    if 4 <= len(approx) <= 6:  # quadrilateral-ish
        x, y, w, h = cv2.boundingRect(approx)
        aspect_ratio = w / h
        area = cv2.contourArea(approx)
        # Filter: roughly square and reasonable size
        if 0.8 <= aspect_ratio <= 1.2 and area > 2000:
            cube_contour = approx
            break

if cube_contour is None:
    print("No cube detected! Make sure background is plain and thresholds are correct.")
    exit()

# ---------------------------
# 4. Draw bounding box
# ---------------------------
cv2.drawContours(img, [cube_contour], -1, (0, 0, 255), 7)  # red, thick
# cv2.imshow("Detected Cube", img)
# cv2.waitKey(0)
#cv2.destroyAllWindows()

# ---------------------------
# 5. Order points correctly
# ---------------------------
pts = np.array([pt[0] for pt in cube_contour], dtype='float32')

s = pts.sum(axis=1)
diff = np.diff(pts, axis=1)

top_left = pts[np.argmin(s)]
bottom_right = pts[np.argmax(s)]
top_right = pts[np.argmin(diff)]
bottom_left = pts[np.argmax(diff)]

pts_src_ordered = np.array([top_left, top_right, bottom_right, bottom_left], dtype='float32')

# ---------------------------
# 6. Perspective transform
# ---------------------------
size = 300  # output square size
pts_dst = np.array([[0,0],[size,0],[size,size],[0,size]], dtype='float32')
M = cv2.getPerspectiveTransform(pts_src_ordered, pts_dst)
top_face = cv2.warpPerspective(img, M, (size, size))  # keep color

# cv2.imshow("Top Face", top_face)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# ---------------------------
# 7. Split into 3x3 stickers
# ---------------------------
cell_size = size // 3
stickers = []

for i in range(3):
    row = []
    for j in range(3):
        sticker = top_face[i*cell_size:(i+1)*cell_size, j*cell_size:(j+1)*cell_size].copy()
        # Optional: draw border for visibility
        cv2.rectangle(sticker, (0,0), (cell_size-1, cell_size-1), (0,0,255), 2)
        row.append(sticker)
    stickers.append(row)

# ---------------------------
# 7. Draw 3x3 sticker grid on top_face
# ---------------------------
cell_size = size // 3
top_face_with_grid = top_face.copy()  # make a copy to draw on

for i in range(3):
    for j in range(3):
        x_start = j * cell_size
        y_start = i * cell_size
        x_end = (j+1) * cell_size - 1
        y_end = (i+1) * cell_size - 1
        cv2.rectangle(top_face_with_grid, (x_start, y_start), (x_end, y_end), (0,0,255), 2)  # red borders

# ---------------------------
# 8. Display the entire top face with sticker boxes
# ---------------------------
cv2.imshow("Top Face with Sticker Grid", top_face_with_grid)
cv2.waitKey(0)
cv2.destroyAllWindows()

# ---------------------------
# 9. Find the colours of each sticker
# --------------------------



def get_dominant_color(sticker):
    # Resize to speed up processing
    small_sticker = cv2.resize(sticker, (50, 50))
    # Reshape to a list of pixels
    pixels = small_sticker.reshape((-1, 3))
    # Convert to float32 for k-means
    pixels = np.float32(pixels)

    # Define criteria and apply k-means
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10, 1.0)
    k = 3  # number of clusters
    _, labels, centers = cv2.kmeans(pixels, k, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)

    # Count labels to find most popular
    label_counts = np.bincount(labels.flatten())
    dominant_color = centers[np.argmax(label_counts)]

    return dominant_color.astype(int)  # return as integer RGB values

sticker_colors = []
for i in range(3):
    row_colors = []
    for j in range(3):
        color = get_dominant_color(stickers[i][j])
        row_colors.append(color)
    sticker_colors.append(row_colors)

# Print the detected colors
for i in range(3):
    for j in range(3):
        print(f"Sticker ({i},{j}): Color (BGR) = {sticker_colors[i][j]}")   