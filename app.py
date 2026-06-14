import os
import pandas as pd
import easyocr

INPUT_FOLDER = "invoice_images"
OUTPUT_FOLDER = "extracted_data"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

reader = easyocr.Reader(['en'])

def process_image(image_path):
    results = reader.readtext(image_path)

    extracted_text = []

    for item in results:
        extracted_text.append(item[1])

    return extracted_text

def main():
    for file in os.listdir(INPUT_FOLDER):
        if file.endswith((".jpg", ".jpeg", ".png")):
            image_path = os.path.join(INPUT_FOLDER, file)

            text = process_image(image_path)

            df = pd.DataFrame({"Extracted_Text": text})

            output_file = os.path.join(
                OUTPUT_FOLDER,
                file.split(".")[0] + ".csv"
            )

            df.to_csv(output_file, index=False)

            print(f"Processed {file}")

if __name__ == "__main__":
    main()