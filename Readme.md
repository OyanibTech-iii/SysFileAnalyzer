# Malware Sentinel 🛡️

A lightweight desktop application for analyzing files and detecting potential malware using the VirusTotal API.

## Features

- **Drag & Drop Interface**: Simply drag files onto the application window to scan them
- **SHA256 Hash Calculation**: Generates cryptographic file hashes for identification
- **VirusTotal Integration**: Cross-references files against VirusTotal's extensive malware database
- **Real-time Results**: Displays scan results in an easy-to-read log
- **Multi-threaded Scanning**: Non-blocking file scanning using worker threads

## System Requirements

- Python 3.8 or higher
- PySide6 (Qt for Python)
- Internet connection (for VirusTotal API lookups)

## Installation

### Clone the Repository

```bash
git clone <https://github.com/OyanibTech-iii/SysFileAnalyzer.gitl>
cd "SysFileAnalyzer"
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

The main dependencies are:
- **PySide6**: GUI framework
- **requests**: HTTP library for VirusTotal API calls

## Setup

### Configure API Key

Before using the application, you need to obtain a VirusTotal API key:

1. Visit [VirusTotal.com](https://www.virustotal.com)
2. Create a free account or sign in
3. Navigate to your API key settings
4. Copy your API key
5. Open `ui/main_window.py` and replace the `api_key` variable with your key:

```python
self.api_key = "your-virustotal-api-key-here"
```

## Usage

### Running the Application

```bash
python main.py
```

### Scanning Files

1. Launch the application
2. Drag and drop a file onto the "Drag & Drop Files Here" area
3. Wait for the scan to complete
4. View results in the results log

### Understanding Results

- **Clean**: File is not flagged as malicious
- **Malicious**: File detected as potentially dangerous
- **Unknown (Not in database)**: File not yet analyzed by VirusTotal

## Project Structure

```
File Analyzer/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── Readme.md              # This file
├── assets/
│   └── styles.qss         # Qt stylesheets
├── Core/
│   ├── __init__.py
│   ├── scanner.py         # File hash & VirusTotal API logic
│   └── worker.py          # Threading worker for async scanning
└── ui/
    ├── __init__.py
    ├── main_window.py     # Main application window
    └── widgets.py         # Custom UI components
```

## How It Works

1. **File Upload**: User drags a file onto the application
2. **Hash Generation**: `scanner.py` calculates SHA256 hash of the file
3. **API Request**: Hash is sent to VirusTotal API for analysis
4. **Worker Thread**: `worker.py` handles the API call on a background thread
5. **Results Display**: Findings are displayed in the results log

## Security Notes

⚠️ **Important**: 
- Never commit your VirusTotal API key to version control
- Consider using environment variables for sensitive credentials
- This tool is for analysis purposes only; always use caution with unknown files

## Requirements

See `requirements.txt` for a complete list of dependencies. To generate this file:

```bash
pip freeze > requirements.txt
```

## Future Enhancements

- [ ] Configuration UI for API key management
- [ ] Batch file scanning
- [ ] Scan history and database
- [ ] Additional threat intelligence sources
- [ ] File metadata extraction
- [ ] Export scan results to file

## Troubleshooting

**Issue**: "Invalid API Key" error
- Solution: Verify your API key is correct and hasn't expired

**Issue**: "Unknown (Not in database)"
- Solution: File hasn't been analyzed by VirusTotal yet; this is normal for new files

**Issue**: Application freezes during scan
- Solution: This is normal for large files; the threading ensures the UI remains responsive

## License

This project is provided as-is for educational and personal use.

## Contributing

Feel free to fork, modify, and improve this project!
