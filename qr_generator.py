# qr_generator.py
# Assignment: QR Code Generator for Biox Systems (Advanced Artificial Intelligence)
# Author: [Your Name]
# Date: [Current Date]

import qrcode 
import os # Imported for better file path management/confirmation

# --- Configuration Constants ---
# Use a constant for the output filename
OUTPUT_FILENAME = "biox_url_qrcode.png"

def generate_qr_code(url_data: str, filename: str) -> bool:
    """
    Generates a high-quality QR code image from a URL string and saves it.
    """
    url_data = url_data.strip()
    if not url_data:
        print("Error: The input URL cannot be empty.")
        return False
        
    try:
        # 1. Create a QR Code object with high error correction (H=30%)
        # High correction is robust for real-world use cases like Biox Systems.
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )

        # 2. Add the data and generate the matrix
        qr.add_data(url_data)
        qr.make(fit=True)

        # 3. Create the QR code image object
        img = qr.make_image(fill_color="black", back_color="white")

        # 4. Save the image file
        full_path = os.path.join(os.getcwd(), filename)
        img.save(full_path)
        
        print(f"\n✅ Success! QR Code generated for '{url_data}'")
        print(f"Image saved to: {full_path}")
        
        return True

    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")
        return False

# --- Main Execution Block ---
if __name__ == "__main__":
    
    print("--- Biox Systems QR Code Generator (Advanced AI) ---")
    
    # Get the URL input from the user
    input_url = input("Enter the URL address to encode (e.g., https://www.bioxsystems.com): ")
    
    # Call the main generation function
    generate_qr_code(input_url, OUTPUT_FILENAME)
    
    print("---------------------------------------------------")