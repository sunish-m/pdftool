# PDF Conversion & Manipulation Toolkit

A production-ready Python toolkit for PDF conversion and manipulation with support for Google Docs, Microsoft Word, and PDF merging operations.

## Features

### 📄 PDF to Google Docs Converter
- Convert PDF files to Google Docs format
- Preserve formatting, alignment, spacing, and layout
- OAuth2 authentication with Google Drive API
- Automatic upload and conversion

### 📝 PDF to Word (.docx) Converter
- High-fidelity PDF to DOCX conversion
- Maintains alignment, fonts, spacing, and tables
- Preserves document structure and formatting
- Uses advanced layout analysis

### 🔗 PDF Merger
- Merge multiple PDF files into one
- Preserve original formatting and layout
- Custom merge order support
- Batch processing capability

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. Clone or download this repository

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. For Google Docs conversion, set up Google Drive API:
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project or select existing one
   - Enable Google Drive API
   - Create OAuth 2.0 credentials (Desktop app)
   - Download credentials and save as `credentials.json` in the project root

## Usage

### Command Line Interface

The toolkit provides a simple CLI interface:

```bash
# Convert PDF to Google Docs
python main.py to-gdocs input.pdf --output "My Document"

# Convert PDF to Word
python main.py to-docx input.pdf --output output.docx

# Merge PDFs
python main.py merge file1.pdf file2.pdf file3.pdf --output merged.pdf
```

### Programmatic Usage

```python
from converters.pdf_to_gdocs import PDFToGoogleDocsConverter
from converters.pdf_to_docx import PDFToWordConverter
from converters.pdf_merger import PDFMerger

# PDF to Google Docs
gdocs_converter = PDFToGoogleDocsConverter('credentials.json')
doc_url = gdocs_converter.convert('input.pdf', 'My Document')

# PDF to Word
word_converter = PDFToWordConverter()
word_converter.convert('input.pdf', 'output.docx')

# Merge PDFs
merger = PDFMerger()
merger.merge(['file1.pdf', 'file2.pdf'], 'merged.pdf')
```

## Project Structure

```
PDF_To_Doc/
├── converters/
│   ├── __init__.py
│   ├── pdf_to_gdocs.py      # Google Docs converter
│   ├── pdf_to_docx.py       # Word converter
│   └── pdf_merger.py        # PDF merger utility
├── utils/
│   ├── __init__.py
│   ├── auth.py              # Google OAuth2 authentication
│   ├── validators.py        # Input validation
│   └── logger.py            # Logging configuration
├── main.py                  # CLI entry point
├── requirements.txt         # Dependencies
├── .env.example            # Environment variables template
└── README.md               # This file
```

## Configuration

Create a `.env` file in the project root (optional):

```env
# Google Drive API settings
GOOGLE_CREDENTIALS_FILE=credentials.json
GOOGLE_TOKEN_FILE=token.json

# Logging
LOG_LEVEL=INFO
LOG_FILE=pdf_converter.log
```

## Error Handling

The toolkit includes comprehensive error handling:
- File validation (existence, format, permissions)
- API authentication errors
- Conversion failures with detailed messages
- Network connectivity issues
- Invalid input handling

## Authentication (Google Drive)

First-time usage will open a browser window for OAuth2 authentication:
1. Sign in to your Google account
2. Grant necessary permissions
3. Token will be saved for future use

## Limitations

- **PDF to Google Docs**: Complex layouts may require manual adjustment
- **PDF to Word**: Scanned PDFs work best with OCR preprocessing
- **PDF Merger**: Very large files may require significant memory

## Troubleshooting

### Google Drive API Issues
- Ensure `credentials.json` is in the project root
- Check that Google Drive API is enabled in Google Cloud Console
- Delete `token.json` and re-authenticate if needed

### Conversion Quality
- For best results, use text-based PDFs (not scanned images)
- Complex tables and graphics may need manual adjustment
- Font availability affects Word conversion quality

## License

MIT License - Feel free to use and modify as needed.

## Contributing

Contributions are welcome! Please ensure:
- Code follows PEP 8 style guidelines
- All functions include docstrings
- Error handling is comprehensive
- Tests are included for new features

## Support

For issues or questions, please open an issue on the repository.
