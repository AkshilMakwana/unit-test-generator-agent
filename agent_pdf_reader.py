"""Read PDF requirement documents as the PDF Reader Agent."""

import re  # Import re so extracted PDF text can be cleaned with whitespace patterns.
import time  # Import time so the agent can measure PDF reading duration.
from pathlib import Path  # Import Path so PDF file checks are simple and portable.

from PyPDF2 import PdfReader  # Import PdfReader so text can be extracted from PDF pages.

from circuit_breaker import CircuitBreaker  # Import the safety wrapper that prevents repeated PDF reader crashes.
from system_logger import SystemLogger  # Import the logger that records every PDF reader action to JSON.


def extract_pdf_text(pdf_path):
    """Open a PDF file, extract all page text, and return cleaned text plus page count."""
    reader = PdfReader(pdf_path)  # Open the PDF file using PyPDF2.
    page_texts = []  # Start an empty list to collect text from each page.

    for page in reader.pages:  # Loop through every page in the PDF document.
        page_text = page.extract_text() or ""  # Extract page text and fall back to an empty string when none is found.
        page_texts.append(page_text)  # Store this page's text for later combining.

    combined_text = "\n".join(page_texts)  # Combine all page text into one string separated by newlines.
    cleaned_text = re.sub(r"[ \t]+", " ", combined_text)  # Collapse repeated spaces and tabs into single spaces.
    cleaned_text = re.sub(r"\n\s*\n+", "\n", cleaned_text)  # Remove extra blank lines from the extracted text.
    cleaned_text = "\n".join(line.strip() for line in cleaned_text.splitlines())  # Trim whitespace from each line.
    cleaned_text = cleaned_text.strip()  # Trim whitespace from the start and end of the full text.

    return cleaned_text, len(reader.pages)  # Return the cleaned text and the number of pages read.


class PDFReaderAgent:
    """Agent that extracts business rules from PDF requirements documents."""

    def __init__(self) -> None:
        """Create the PDF reader agent with its safety and logging helpers."""
        self.name = "pdf_reader"  # Store the fixed name used in logs and circuit breaker messages.
        self.circuit_breaker = CircuitBreaker("pdf_reader")  # Create a circuit breaker dedicated to this agent.
        self.logger = SystemLogger()  # Create a logger for this agent's current run session.

    def run(self, pdf_path):
        """Read a PDF requirements document and return extracted rule text."""
        try:  # Wrap the whole run so unexpected PDF reader errors are logged instead of crashing the system.
            start_time = time.perf_counter()  # Record a high-resolution start time for duration calculation.
            path = Path(pdf_path)  # Convert the provided PDF path into a Path object for validation.
            self.logger.log(  # Log that the PDF reader is beginning work on the requested file.
                self.name,
                "start_pdf_read",
                "STARTED",
                f"Reading PDF: {pdf_path}",
            )

            if not path.exists():  # Check whether the requested file path exists.
                self.logger.log_error(  # Record a missing-file error in the system log.
                    self.name,
                    "read_pdf",
                    f"PDF file not found: {pdf_path}",
                )
                return None  # Stop because there is no file to read.

            if path.suffix.lower() != ".pdf":  # Check whether the requested file has a PDF extension.
                self.logger.log_error(  # Record an invalid-file-type error in the system log.
                    self.name,
                    "read_pdf",
                    f"File is not a PDF: {pdf_path}",
                )
                return None  # Stop because only PDF files are supported.

            extraction_result = self.circuit_breaker.call(extract_pdf_text, str(path))  # Safely extract text from the PDF.

            if extraction_result is None:  # Treat None as either a blocked circuit or a failed PDF extraction.
                self.logger.log_error(  # Record the failed PDF extraction in the system log.
                    self.name,
                    "read_pdf",
                    f"PDF extraction failed for {pdf_path}",
                )
                return None  # Stop because no extracted text is available.

            extracted_text, page_count = extraction_result  # Unpack the cleaned text and page count from the helper result.
            word_count = len(extracted_text.split())  # Count words by splitting the cleaned extracted text.
            duration_ms = int((time.perf_counter() - start_time) * 1000)  # Convert elapsed seconds into milliseconds.
            result = {  # Build the structured PDF reader result dictionary.
                "pdf_path": path.name,  # Store only the PDF filename in the result.
                "page_count": page_count,  # Store how many pages were read.
                "word_count": word_count,  # Store how many words were extracted.
                "extracted_text": extracted_text,  # Store the full cleaned text content.
                "rules_summary": extracted_text[:500],  # Store the first five hundred characters as a quick summary.
            }
            self.logger.log(  # Record successful PDF extraction with word and page counts.
                self.name,
                "read_pdf",
                "SUCCESS",
                f"Extracted {word_count} words from {page_count} pages",
                duration_ms,
            )
            return result  # Return the structured PDF extraction result to the caller.

        except Exception as error:  # Catch any unexpected error from validation, logging, or extraction handling.
            self.logger.log_error(  # Record the unexpected error in the system log.
                self.name,
                "read_pdf",
                str(error),
            )
            return None  # Return None so the multi-agent system can continue safely.


if __name__ == "__main__":  # Run this readiness test only when the file is executed directly.
    agent = PDFReaderAgent()  # Create the PDF reader agent with its logger and circuit breaker.
    fake_requirements_path = Path("fake_requirements.txt")  # Create a path for a pretend requirements text file.
    fake_requirements_path.write_text(  # Write a small text file to show that real PDF input is still required.
        "This is not a real PDF. Use an actual .pdf requirements file for extraction.",
        encoding="utf-8",
    )
    print("Created fake_requirements.txt as a placeholder, but a real PDF would be needed.")  # Explain the placeholder file.
    print("PDF Reader Agent ready. Provide a .pdf file path to extract rules.")  # Print the requested readiness message.
    agent.circuit_breaker.status()  # Print the PDF reader circuit breaker status after the readiness test.
    agent.logger.print_session_summary()  # Print the logger summary for this readiness session.
