"""
Simple script to convert PDF to Word with OCR support.
"""

import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from converters.enhanced_pdf_to_docx import EnhancedPDFToWordConverter

def main():
    if len(sys.argv) < 3:
        print("Usage: python convert_with_ocr.py <input.pdf> <output.docx>")
        print("\nExample:")
        print('  python convert_with_ocr.py "input.pdf" "output.docx"')
        sys.exit(1)
    
    input_pdf = sys.argv[1]
    output_docx = sys.argv[2]
    
    print(f"Converting: {input_pdf}")
    print(f"Output: {output_docx}")
    print("\nStarting OCR conversion...")
    
    converter = EnhancedPDFToWordConverter()
    
    try:
        result = converter.convert_with_ocr(input_pdf, output_docx)
        
        print(f"\n✓ Conversion successful!")
        print(f"  Method: {result['method']}")
        print(f"  Pages converted: {result['pages_converted']}")
        print(f"  Output file: {result['output_file']}")
        
    except Exception as e:
        print(f"\n✗ Conversion failed: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
