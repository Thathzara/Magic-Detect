# 🔍 Magic Detect

Magic Detect is a high-performance Linux CLI utility that unmasks a file's "true" identity. By analyzing Magic Numbers (binary headers) instead of just extensions, it exposes tampered files—like scripts hiding behind image extensions.

✨ Key Features

* Global Command: Run instantly from any directory with magic-detect.

* Drag-and-Drop: Seamlessly input paths by dragging files into your terminal.

* Tamper Alert: Instant visual feedback when binary data doesn't match the extension.

* CSV-Driven: Effortlessly update signatures via magicNumbers.csv.

* Intelligent Aliasing: Resolves common duplicates (e.g., jpg vs jpeg) automatically.

🚀 Installation

Install the tool globally on your Linux system in seconds:

1. Clone & Enter

git clone [https://github.com/Thathzara/Magic-Detect.git](https://github.com/Thathzara/Magic-Detect.git)

cd Magic-Detect

2. Register Global Command

sudo cp detect_type.py /usr/local/bin/magic-detect

sudo chmod +x /usr/local/bin/magic-detect


Note: Ensure magicNumbers.csv is present in your working directory, or update the script to use an absolute path.

🛠 Usage

Launch the detector:

magic-detect
# Use sudo for root-owned system files
sudo magic-detect


Quick Start:

Drop it: Drag your target file into the terminal window.

Scan it: Hit ENTER.

Analyze: Check the results for Tamper Status and Real Type.

📊 Database Customization

The core logic uses magicNumbers.csv. You can expand the database using the format:
MagicNumber;FileType

Example:
89504E470D0A1A0A;PNG (Portable Network Graphics)

⚖️ License

Distributed under the MIT License. See LICENSE for more information.
