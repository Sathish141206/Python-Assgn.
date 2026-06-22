import numpy as np

def apply_filter(image, kernel):
    rows, cols = image.shape
    output = np.zeros((rows, cols))
    
    # zero-padding
    padding = np.zeros((rows + 2, cols + 2))
    for i in range(rows):
        for j in range(cols):
            padding[i+1][j+1] = image[i][j]
    
    # Convolution with sliding window
    for i in range(rows):
        for j in range(cols):
            total = 0
            for ki in range(3):
                for kj in range(3):
                    total += padding[i + ki][j + kj] * kernel[ki][kj]
    
            # Clipping to the 0-255 range
            if total < 0:
                total = 0
            elif total > 255:
                total = 255

            output[i][j] = total
    
    return output.astype(int)


# Testing
# dummy_img = np.array([
#     [10, 10, 10],
#     [10, 50, 10],
#     [10, 10, 10]
# ])

# edge_kernel = np.array([
#     [-1, -1, -1],
#     [-1,  8, -1],
#     [-1, -1, -1]
# ])

# print(apply_filter(dummy_img, edge_kernel))