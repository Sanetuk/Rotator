# PDF Rotator and Splitter

A simple Python script to rotate and split PDF files.

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```bash
   cd Rotator
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Place the PDF files you want to process into the `source` directory (or a directory of your choice).
2. Run the script from the command line.

```bash
python rotator.py [options]
```

### Options

*   `-s`, `--source`: Specify the source directory where your PDF files are located. Defaults to `source`.
*   `-o`, `--output`: Specify the output directory where the processed files will be saved. Defaults to `output`.

### Example

To process files from a directory named `my_pdfs` and save them to `my_results`:

```bash
python rotator.py --source my_pdfs --output my_results
```

After running the script, you will be prompted to choose an operation (rotate or split) and select a file to process.
