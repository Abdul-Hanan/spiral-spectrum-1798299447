import os
import cv2
import numpy as np

def generate_synthetic_image(width=400, height=400):
    """Generates a vibrant colorful synthetic target image to process."""
    img = np.zeros((height, width, 3), dtype=np.uint8)
    center_x, center_y = width // 2, height // 2
    
    # Create a nice radial and angular pattern
    y, x = np.ogrid[:height, :width]
    dist = np.sqrt((x - center_x)**2 + (y - center_y)**2)
    angle = np.arctan2(y - center_y, x - center_x)
    
    # Combine angle and distance to make colorful spirals
    b = np.uint8((np.sin(angle * 3 + dist * 0.05) + 1) * 127.5)
    g = np.uint8((np.cos(angle * 5 - dist * 0.03) + 1) * 127.5)
    r = np.uint8((np.sin(dist * 0.1) + 1) * 127.5)
    
    img = cv2.merge([b, g, r])
    return img

def extract_spiral_pixels(img, max_radius=None):
    """
    Extracts pixels along an Archimedean spiral starting from the center outward.
    """
    h, w, _ = img.shape
    center_x, center_y = w / 2.0, h / 2.0
    
    if max_radius is None:
        max_radius = min(center_x, center_y)
        
    # Spiral parameters
    # r = b * theta -> theta ranges from 0 to max_theta
    b_param = 2.0  
    max_theta = max_radius / b_param
    
    # Generate dense theta values
    num_samples = int(max_theta * 50)
    if num_samples < 100:
        num_samples = 100
        
    thetas = np.linspace(0, max_theta, num_samples)
    radii = b_param * thetas
    
    xs = center_x + radii * np.cos(thetas)
    ys = center_y + radii * np.sin(thetas)
    
    # Filter points that fall within image bounds
    valid = (xs >= 0) & (xs < w) & (ys >= 0) & (ys < h)
    xs = xs[valid]
    ys = ys[valid]
    
    # Sample pixels using bilinear interpolation (remap) or direct rounding
    # For high fidelity along continuous paths, map_coordinates or cv2.remap is ideal.
    # Here we construct a float map for cv2.remap.
    map_x = xs.astype(np.float32)
    map_y = ys.astype(np.float32)
    
    # Reshape coordinates to a 1xN image for remap
    map_x = map_x.reshape(1, -1)
    map_y = map_y.reshape(1, -1)
    
    sampled_line = cv2.remap(img, map_x, map_y, interpolation=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    
    # sampled_line shape is (1, N, 3)
    return sampled_line[0]

def main():
    print("Generating synthetic input image...")
    input_img = generate_synthetic_image(500, 500)
    input_path = "input_target.png"
    cv2.imwrite(input_path, input_img)
    print(f"Saved input image to {input_path}")
    
    print("Extracting pixels along outward spiral path...")
    spiral_pixels = extract_spiral_pixels(input_img)
    
    # Stretch horizontally to create a nice profile banner (e.g., height = 100px)
    banner_height = 120
    # Repeat the 1D pixel array vertically to make a 2D image banner
    banner = np.tile(spiral_pixels, (banner_height, 1, 1))
    
    output_path = "spiral_gradient.png"
    cv2.imwrite(output_path, banner)
    print(f"Saved spiral gradient profile to {output_path}")
    print("Execution complete.")

if __name__ == "__main__":
    main()