# Text Line Remover Pro

A professional desktop application for efficiently removing lines from text files based on pattern matching.

**Author:** Jonathan Miranda  
**Version:** 1.0.0  
**License:** MIT

## Overview

Text Line Remover Pro is a Python-based GUI application that simplifies the process of cleaning large text files by removing lines containing specific patterns. Built with Tkinter, it offers a user-friendly interface with advanced features like regex support, undo/redo functionality, and file management.

## Features

### Core Functionality
- **Pattern Matching**: Remove any line containing specified text
- **Case Sensitivity**: Toggle between case-sensitive and case-insensitive matching
- **Regular Expressions**: Support for advanced regex pattern matching
- **Real-time Statistics**: View count of removed and remaining lines

### Professional Features
- **Undo/Redo**: Full history tracking (up to 50 operations)
- **File Operations**: Open and save text files directly
- **Clipboard Integration**: One-click copy to clipboard
- **Keyboard Shortcuts**: Speed up your workflow
- **Status Bar**: Real-time feedback on operations
- **Configuration Persistence**: Remembers window size between sessions

### User Interface
- Clean, modern design using ttk widgets
- Scrollable text areas for large files
- Intuitive menu bar (File, Edit, Help)
- Clear visual separation between input and output

## Installation

### Prerequisites
- Python 3.7 or higher
- tkinter (usually included with Python)

### Setup

1. Clone this repository:
```bash
git clone https://github.com/yourusername/text-line-remover-pro.git
cd text-line-remover-pro
```

2. No additional dependencies required! The app uses only Python standard library.

3. Run the application:
```bash
python text_remover_pro.py
```

## Usage

### Basic Usage

1. **Paste or load text**: Either paste text directly into the input area or use `File > Open` to load a text file
2. **Enter search pattern**: Type the text pattern you want to remove in the "Text to remove" field
3. **Configure options**: Toggle case sensitivity or regex mode as needed
4. **Remove lines**: Click "Remove Matching Lines" or press Enter
5. **Review output**: Check the cleaned text in the output area with statistics

### Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+O` | Open text file |
| `Ctrl+S` | Save output to file |
| `Ctrl+Z` | Undo last operation |
| `Ctrl+Y` | Redo operation |
| `Enter` | Execute removal (when search field is focused) |

### Advanced Features

#### Regular Expression Mode
Enable "Use regex" checkbox to use powerful pattern matching:
```
Remove lines with emails: \S+@\S+\.\S+
Remove lines with numbers: \d+
Remove lines starting with #: ^#.*
```

#### Case Sensitivity
Toggle the "Case sensitive" checkbox to control whether matching considers letter case.

## Use Cases

- **Log File Cleaning**: Remove debug or info lines from logs
- **Data Processing**: Filter out unwanted rows from CSV/text data
- **Code Cleanup**: Remove commented lines or specific patterns
- **Email Processing**: Filter out specific senders or subjects
- **Report Generation**: Clean up raw data before analysis

## Configuration

The application stores preferences in `~/.textremover_config.json` including:
- Window size and position
- Recent file locations (future feature)

## Technical Details

### Architecture
- **Object-Oriented Design**: Clean class-based structure for maintainability
- **Separation of Concerns**: UI, business logic, and configuration management are separated
- **Error Handling**: Comprehensive exception handling for robust operation

### File Structure
```
text-line-remover-pro/
├── text_remover_pro.py    # Main application file
├── README.md              # This file
└── LICENSE                # MIT License
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

### Development Setup
1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Roadmap

- [ ] Export to multiple formats (JSON, CSV)
- [ ] Batch processing for multiple files
- [ ] Custom themes/dark mode
- [ ] Search and replace functionality
- [ ] Line number display
- [ ] Multi-pattern removal in one operation

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Author

**Jonathan Miranda**
- Location: Cleveland, Tennessee
- Specialization: Cybersecurity & IT Operations

## Acknowledgments

- Built with Python's tkinter library
- Inspired by the need for efficient text processing tools in IT operations

## Support

If you encounter any issues or have questions:
1. Check the [Issues](https://github.com/yourusername/text-line-remover-pro/issues) page
2. Create a new issue with detailed description
3. Include Python version and OS information

---

**Happy Text Processing! 🚀**
