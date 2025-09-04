import PyPDF2
import os
import glob
import argparse

def setup_directories(source_dir, output_dir):
    """Ensures that the source and output directories exist."""
    os.makedirs(source_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)

def select_file_from_source(source_dir):
    """Lists PDF files in the source directory and prompts the user to select one."""
    print(f"\nSelect a PDF file from the '{source_dir}' directory:")
    pdf_files = glob.glob(os.path.join(source_dir, '*.pdf'))
    
    if not pdf_files:
        print(f"\nNo PDF files found in the '{source_dir}' directory.")
        print(f"Please add some PDF files to the '{source_dir}' folder and run the script again.")
        return None

    for i, file_path in enumerate(pdf_files):
        print(f"{i + 1}. {os.path.basename(file_path)}")

    while True:
        try:
            choice = input("\nEnter the number of the file to process: ")
            selected_index = int(choice) - 1
            if 0 <= selected_index < len(pdf_files):
                return pdf_files[selected_index]
            else:
                print("Invalid number. Please select a number from the list.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def rotate_pdf(input_path, output_path, direction):
    """Rotates a PDF file and saves it."""
    angle = 0
    if direction == '1': angle = 90   # Clockwise
    elif direction == '2': angle = 270 # Counter-clockwise
    elif direction == '3': angle = 180 # 180 degrees

    with open(input_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        writer = PyPDF2.PdfWriter()
        for page in reader.pages:
            writer.add_page(page.rotate(angle))
        with open(output_path, 'wb') as output_file:
            writer.write(output_file)

def split_pdf(input_path, output_dir):
    """Splits a PDF into individual pages in a specified directory."""
    os.makedirs(output_dir, exist_ok=True)
    with open(input_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        for i, page in enumerate(reader.pages):
            writer = PyPDF2.PdfWriter()
            writer.add_page(page)
            base_name = os.path.splitext(os.path.basename(input_path))[0]
            output_path = os.path.join(output_dir, f"{base_name}_page_{i + 1}.pdf")
            with open(output_path, 'wb') as output_file:
                writer.write(output_file)
    return len(reader.pages)

def rotate_pdf_ui(source_dir, output_dir):
    """UI for the PDF rotation workflow."""
    input_path = select_file_from_source(source_dir)
    if not input_path:
        return

    print("\nSelect a rotation direction:")
    print("1. Clockwise (90 degrees)")
    print("2. Counter-clockwise (90 degrees)")
    print("3. 180 degrees")
    
    direction = ""
    while direction not in ['1', '2', '3']:
        direction = input("Enter the number for the rotation direction: ")
        if direction not in ['1', '2', '3']:
            print("Invalid selection. Please enter 1, 2, or 3.")

    file_name = os.path.basename(input_path)
    file_base, file_ext = os.path.splitext(file_name)
    output_path = os.path.join(output_dir, f"{file_base}_rotated{file_ext}")
    
    rotate_pdf(input_path, output_path, direction)
    print(f"\nSuccessfully rotated the PDF and saved it as '{output_path}'")

def split_pdf_ui(source_dir, output_dir):
    """UI for the PDF splitting workflow."""
    input_path = select_file_from_source(source_dir)
    if not input_path:
        return
    
    file_name_base = os.path.splitext(os.path.basename(input_path))[0]
    split_output_dir = os.path.join(output_dir, f"{file_name_base}_split")
    
    num_pages = split_pdf(input_path, split_output_dir)
    print(f"\nSuccessfully split the PDF into {num_pages} pages.")
    print(f"Files are saved in the '{split_output_dir}' directory.")

def main():
    """Main function to run the application."""
    parser = argparse.ArgumentParser(description="Rotate and split PDF files.")
    parser.add_argument("-s", "--source", default="source", help="Source directory for PDF files.")
    parser.add_argument("-o", "--output", default="output", help="Output directory for processed files.")
    args = parser.parse_args()

    setup_directories(args.source, args.output)
    
    print("--- PDF Rotator and Splitter ---")
    print("Select an operation:")
    print("1. Rotate PDF")
    print("2. Split PDF into pages")
    
    choice = ""
    while choice not in ['1', '2']:
        choice = input("Enter the number for the operation: ")
        if choice == '1':
            rotate_pdf_ui(args.source, args.output)
        elif choice == '2':
            split_pdf_ui(args.source, args.output)
        else:
            print("Invalid selection. Please enter 1 or 2.")

if __name__ == "__main__":
    main()
