import matplotlib.pyplot as plt
import matplotlib.image as mpimg

def plot_heart_anatomy(anomaly_type):
    # Load the heart anatomy image
    img = mpimg.imread('heart.jpg')  # Replace with your actual image file
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.imshow(img)
    
    # Highlight areas based on the type of arrhythmia
    # Example positions, these need to be adjusted based on the actual image
    atria_coords = (606, 495)
    ventricles_coords = (766, 782)
        
    # Highlight atria
    atria_circle = plt.Circle(atria_coords, 50, color='r', alpha=0.5)
    ax.add_patch(atria_circle)
        
    # Highlight ventricles
    ventricles_circle = plt.Circle(ventricles_coords, 50, color='r', alpha=0.5)
    ax.add_patch(ventricles_circle)

plot_heart_anatomy('img')
