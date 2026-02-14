"""
PDF Conversion & Manipulation Toolkit - CLI Interface

A production-ready toolkit for PDF conversion and manipulation.
"""

import sys
import os
from pathlib import Path

import click
from colorama import init, Fore, Style

# Initialize colorama for Windows support
init(autoreset=True)

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from converters.pdf_to_gdocs import PDFToGoogleDocsConverter
from converters.pdf_to_docx import PDFToWordConverter
from converters.pdf_merger import PDFMerger
from utils.logger import setup_logger
from utils.validators import ValidationError

# Setup logger
logger = setup_logger('pdf_converter', log_file='pdf_converter.log')


def print_success(message: str):
    """Print success message in green."""
    click.echo(f"{Fore.GREEN}[OK] {message}{Style.RESET_ALL}")


def print_error(message: str):
    """Print error message in red."""
    click.echo(f"{Fore.RED}[ERROR] {message}{Style.RESET_ALL}", err=True)


def print_info(message: str):
    """Print info message in blue."""
    click.echo(f"{Fore.BLUE}[INFO] {message}{Style.RESET_ALL}")


def print_warning(message: str):
    """Print warning message in yellow."""
    click.echo(f"{Fore.YELLOW}[WARNING] {message}{Style.RESET_ALL}")


@click.group()
@click.version_option(version='1.0.0', prog_name='PDF Toolkit')
def cli():
    """
    PDF Conversion & Manipulation Toolkit
    
    A comprehensive toolkit for converting PDFs to Google Docs and Word,
    and merging multiple PDF files.
    """
    pass


@cli.command('to-gdocs')
@click.argument('pdf_file', type=click.Path(exists=True))
@click.option('--output', '-o', help='Output document name (without extension)')
@click.option('--credentials', '-c', default='credentials.json', help='Path to Google credentials file')
@click.option('--folder-id', '-f', help='Google Drive folder ID to upload to')
@click.option('--keep-pdf/--no-keep-pdf', default=True, help='Keep original PDF in Drive')
def convert_to_gdocs(pdf_file, output, credentials, folder_id, keep_pdf):
    """
    Convert a PDF file to Google Docs format.
    
    Example:
        python main.py to-gdocs document.pdf --output "My Document"
    """
    try:
        print_info(f"Converting {pdf_file} to Google Docs...")
        
        # Initialize converter
        converter = PDFToGoogleDocsConverter(credentials_file=credentials)
        
        # Perform conversion
        result = converter.convert(
            pdf_file,
            output_name=output,
            folder_id=folder_id,
            keep_pdf=keep_pdf
        )
        
        if result['success']:
            print_success(f"Conversion successful!")
            print_info(f"Document name: {result['doc_name']}")
            print_info(f"Document URL: {result['doc_url']}")
            print_info(f"Document ID: {result['doc_id']}")
            
            if result.get('pdf_id'):
                print_info(f"PDF ID: {result['pdf_id']}")
        else:
            print_error("Conversion failed")
            
    except FileNotFoundError as e:
        print_error(str(e))
        print_info("Please download OAuth2 credentials from Google Cloud Console")
        print_info("and save as 'credentials.json' in the project directory")
        sys.exit(1)
    except ValidationError as e:
        print_error(f"Validation error: {str(e)}")
        sys.exit(1)
    except Exception as e:
        print_error(f"Error: {str(e)}")
        logger.exception("Conversion to Google Docs failed")
        sys.exit(1)


@cli.command('to-docx')
@click.argument('pdf_file', type=click.Path(exists=True))
@click.option('--output', '-o', required=True, help='Output .docx file path')
@click.option('--start-page', '-s', default=0, help='Starting page (0-indexed)')
@click.option('--end-page', '-e', type=int, help='Ending page (None = all pages)')
@click.option('--multi-processing/--no-multi-processing', default=False, help='Enable multi-processing')
def convert_to_docx(pdf_file, output, start_page, end_page, multi_processing):
    """
    Convert a PDF file to Microsoft Word (.docx) format.
    
    Example:
        python main.py to-docx document.pdf --output output.docx
    """
    try:
        print_info(f"Converting {pdf_file} to Word (.docx)...")
        
        # Initialize converter
        converter = PDFToWordConverter()
        
        # Perform conversion
        result = converter.convert(
            pdf_file,
            output,
            start_page=start_page,
            end_page=end_page,
            multi_processing=multi_processing
        )
        
        if result['success']:
            print_success(f"Conversion successful!")
            print_info(f"Output file: {result['output_file']}")
            print_info(f"Pages converted: {result['pages_converted']}")
        else:
            print_error("Conversion failed")
            
    except ValidationError as e:
        print_error(f"Validation error: {str(e)}")
        sys.exit(1)
    except Exception as e:
        print_error(f"Error: {str(e)}")
        logger.exception("Conversion to Word failed")
        sys.exit(1)


@cli.command('merge')
@click.argument('pdf_files', nargs=-1, required=True, type=click.Path(exists=True))
@click.option('--output', '-o', required=True, help='Output merged PDF file path')
@click.option('--bookmarks/--no-bookmarks', default=True, help='Add bookmarks for each file')
def merge_pdfs(pdf_files, output, bookmarks):
    """
    Merge multiple PDF files into one.
    
    Example:
        python main.py merge file1.pdf file2.pdf file3.pdf --output merged.pdf
    """
    try:
        if len(pdf_files) < 2:
            print_error("At least 2 PDF files are required for merging")
            sys.exit(1)
        
        print_info(f"Merging {len(pdf_files)} PDF files...")
        
        # Initialize merger
        merger = PDFMerger()
        
        # Perform merge
        result = merger.merge(
            list(pdf_files),
            output,
            bookmarks=bookmarks
        )
        
        if result['success']:
            print_success(f"Merge successful!")
            print_info(f"Output file: {result['output_file']}")
            print_info(f"Files merged: {result['files_merged']}")
            print_info(f"Total pages: {result['total_pages']}")
        else:
            print_error("Merge failed")
            
    except ValidationError as e:
        print_error(f"Validation error: {str(e)}")
        sys.exit(1)
    except Exception as e:
        print_error(f"Error: {str(e)}")
        logger.exception("PDF merge failed")
        sys.exit(1)


@cli.command('split')
@click.argument('pdf_file', type=click.Path(exists=True))
@click.option('--output-dir', '-o', required=True, help='Output directory for split files')
@click.option('--pages-per-file', '-p', default=1, help='Number of pages per output file')
@click.option('--prefix', default='page', help='Prefix for output filenames')
def split_pdf(pdf_file, output_dir, pages_per_file, prefix):
    """
    Split a PDF into multiple files.
    
    Example:
        python main.py split document.pdf --output-dir ./split --pages-per-file 5
    """
    try:
        print_info(f"Splitting {pdf_file}...")
        
        # Initialize merger (which also handles splitting)
        merger = PDFMerger()
        
        # Perform split
        result = merger.split_pdf(
            pdf_file,
            output_dir,
            pages_per_file=pages_per_file,
            prefix=prefix
        )
        
        if result['success']:
            print_success(f"Split successful!")
            print_info(f"Output directory: {result['output_dir']}")
            print_info(f"Files created: {result['total_files']}")
            print_info(result['message'])
        else:
            print_error("Split failed")
            
    except ValidationError as e:
        print_error(f"Validation error: {str(e)}")
        sys.exit(1)
    except Exception as e:
        print_error(f"Error: {str(e)}")
        logger.exception("PDF split failed")
        sys.exit(1)


@cli.command('info')
@click.argument('pdf_file', type=click.Path(exists=True))
def pdf_info(pdf_file):
    """
    Get information about a PDF file.
    
    Example:
        python main.py info document.pdf
    """
    try:
        print_info(f"Getting information for {pdf_file}...")
        
        merger = PDFMerger()
        info = merger.get_pdf_info(pdf_file)
        
        print_success("PDF Information:")
        print_info(f"File path: {info['file_path']}")
        print_info(f"File size: {info['file_size']:,} bytes ({info['file_size'] / 1024 / 1024:.2f} MB)")
        print_info(f"Number of pages: {info['num_pages']}")
        
        if info.get('metadata'):
            print_info("Metadata:")
            for key, value in info['metadata'].items():
                print_info(f"  {key}: {value}")
                
    except ValidationError as e:
        print_error(f"Validation error: {str(e)}")
        sys.exit(1)
    except Exception as e:
        print_error(f"Error: {str(e)}")
        logger.exception("Failed to get PDF info")
        sys.exit(1)


@cli.command('batch-to-docx')
@click.argument('pdf_files', nargs=-1, required=True, type=click.Path(exists=True))
@click.option('--output-dir', '-o', required=True, help='Output directory for .docx files')
@click.option('--multi-processing/--no-multi-processing', default=True, help='Enable multi-processing')
def batch_convert_to_docx(pdf_files, output_dir, multi_processing):
    """
    Convert multiple PDF files to Word format.
    
    Example:
        python main.py batch-to-docx file1.pdf file2.pdf --output-dir ./output
    """
    try:
        print_info(f"Converting {len(pdf_files)} PDF files to Word...")
        
        converter = PDFToWordConverter()
        results = converter.convert_batch(
            list(pdf_files),
            output_dir,
            multi_processing=multi_processing
        )
        
        successful = sum(1 for r in results if r['success'])
        failed = len(results) - successful
        
        print_success(f"Batch conversion complete!")
        print_info(f"Successful: {successful}")
        if failed > 0:
            print_warning(f"Failed: {failed}")
        
        for result in results:
            if result['success']:
                click.echo(f"{Fore.GREEN}  + {Path(result['input_file']).name} -> {Path(result['output_file']).name}{Style.RESET_ALL}")
            else:
                click.echo(f"{Fore.RED}  - {result['input_file']}: {result.get('error', 'Unknown error')}{Style.RESET_ALL}")
                
    except Exception as e:
        print_error(f"Error: {str(e)}")
        logger.exception("Batch conversion failed")
        sys.exit(1)


def main():
    """Main entry point."""
    try:
        cli()
    except KeyboardInterrupt:
        print_warning("\nOperation cancelled by user")
        sys.exit(130)
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        logger.exception("Unexpected error in main")
        sys.exit(1)


if __name__ == '__main__':
    main()
