import pickle
from PIL import Image
import os
import io

# List of image paths
image_paths = [
    r"G:\Last Streamlit\Barishal_predictions_vs_true.png",
    r"G:\Last Streamlit\Barishal_residuals_analysis.png",
    r"G:\Last Streamlit\Chittagong_predictions_vs_true.png",
    r"G:\Last Streamlit\Chittagong_residuals_analysis.png",
    r"G:\Last Streamlit\Cumilla_predictions_vs_true.png",
    r"G:\Last Streamlit\Cumilla_residuals_analysis.png",
    r"G:\Last Streamlit\Dhaka_predictions_vs_true.png",
    r"G:\Last Streamlit\Dhaka_residuals_analysis.png",
    r"G:\Last Streamlit\Khulna_predictions_vs_true.png",
    r"G:\Last Streamlit\Khulna_residuals_analysis.png",
    r"G:\Last Streamlit\Mymensingh_predictions_vs_true.png",
    r"G:\Last Streamlit\Mymensingh_residuals_analysis.png",
    r"G:\Last Streamlit\Rajshahi_predictions_vs_true.png",
    r"G:\Last Streamlit\Rajshahi_residuals_analysis.png",
    r"G:\Last Streamlit\Rangpur_predictions_vs_true.png",
    r"G:\Last Streamlit\Rangpur_residuals_analysis.png",
    r"G:\Last Streamlit\Sylhet_predictions_vs_true.png",
    r"G:\Last Streamlit\Sylhet_residuals_analysis.png"
]

# Dictionary to store image bytes
image_dict = {}

# Load images, resize, convert to JPEG, and store as bytes
for path in image_paths:
    try:
        # Open and load image
        img = Image.open(path).convert('RGB')  # Convert to RGB for JPEG compatibility
        # Resize image to max width of 800 pixels, maintaining aspect ratio
        max_width = 800
        img.thumbnail((max_width, max_width * img.size[1] // img.size[0]), Image.Resampling.LANCZOS)
        # Save to bytes as JPEG with quality=85
        buffer = io.BytesIO()
        img.save(buffer, format='JPEG', quality=85)
        # Use the original filename as the key (with .png extension to match lastapp.py expectations)
        filename = os.path.basename(path)
        image_dict[filename] = buffer.getvalue()
        print(f"Successfully loaded, resized, and compressed: {filename}")
    except Exception as e:
        print(f"Error processing {path}: {str(e)}")

# Save image bytes to pickle file
output_path = r"G:\Last Streamlit\testcapsresult.pkl"
try:
    with open(output_path, 'wb') as f:
        pickle.dump(image_dict, f)
    # Check file size
    file_size_mb = os.path.getsize(output_path) / (1024 * 1024)
    print(f"Successfully saved compressed images to {output_path}. File size: {file_size_mb:.2f} MB")
    if file_size_mb > 25:
        print("Warning: testcapsresult.pkl exceeds 25MB. Consider further reducing image quality or resolution.")
except Exception as e:
    print(f"Error saving pickle file: {str(e)}")