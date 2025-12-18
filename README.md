# Magic Detect

Magic Detect is a high-performance Linux CLI utility that identifies the **true file type** by analyzing magic numbers (binary headers) rather than relying on file extensions. This helps detect tampered or disguised files, such as scripts renamed with image extensions.

## Key Features

- **Global Command**: Run the tool from any directory using `magic-detect`.
- **Drag-and-Drop Support**: Easily provide file paths by dragging files into the terminal.
- **Tamper Detection**: Instantly detects mismatches between file extension and actual binary type.
- **CSV-Driven Signatures**: File signatures are managed through `magicNumbers.csv` for easy updates.
- **Intelligent Aliasing**: Automatically resolves common duplicates (e.g., `jpg` vs `jpeg`).

## Installation

Install Magic Detect globally on a Linux system using the following steps.

### 1. Clone the Repository

```bash
git clone https://github.com/Thathzara/Magic-Detect.git
cd Magic-Detect
```

### 2. Register as a Global Command

```bash
sudo cp detect_type.py /usr/local/bin/magic-detect
sudo chmod +x /usr/local/bin/magic-detect
```

> **Note:** Ensure that `magicNumbers.csv` is available in your working directory, or modify the script to reference an absolute path.

## Usage

Launch the tool using:

```bash
magic-detect
```

Use `sudo` when scanning system-owned or restricted files:

```bash
sudo magic-detect
```

### Quick Start

1. Drag and drop the target file into the terminal.
2. Press **Enter** to start the scan.
3. Review the output for:
   - Detected real file type
   - Declared file extension
   - Tamper status

## Signature Database Customization

Magic Detect uses a CSV-based signature database: `magicNumbers.csv`.

### Format

```text
MagicNumber;FileType
```

### Example

```text
89504E470D0A1A0A;PNG (Portable Network Graphics)
```

You can extend the detection capability by adding new signatures to this file.

## License

This project is distributed under the **MIT License**. See the `LICENSE` file for more details.

