import csv
from pathlib import Path
from crewai import Crew
from agents import ResumeAnalyzerAgent
from tasks import ResumeAnalyzerTask

try:
    import pdfplumber
except ImportError:
    pdfplumber = None


def extract_text_from_pdf(pdf_path: Path) -> str:
    """
    Extract text content from a PDF file.

    Args:
        pdf_path: Path to the PDF file

    Returns:
        str: Extracted text content from the PDF

    Raises:
        ImportError: If pdfplumber is not available
        FileNotFoundError: If PDF file doesn't exist
        Exception: For other PDF reading errors
    """
    if pdfplumber is None:
        raise ImportError(
            "pdfplumber is not installed. Please install it:\n"
            "  pip install pdfplumber"
        )

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    try:
        with pdfplumber.open(pdf_path) as pdf:
            text_parts = []
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)
            return "\n".join(text_parts)

    except Exception as e:
        raise Exception(f"Error reading PDF {pdf_path}: {str(e)}")


def save_result_to_csv(result: str, output_path: Path) -> None:
    """
    Save analysis result to a CSV file.

    Args:
        result: The analysis result text to save
        output_path: Path where the CSV file should be saved
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)

    csv_data = []
    lines = result.split("\n")
    current_section = None
    current_content_lines = []

    def clean_section_name(line: str) -> str:
        """Extract clean section name from header line."""
        line = line.replace("###", "").replace("#", "").strip()
        line = line.rstrip(":")
        return line.strip()

    def format_content(content_lines: list) -> str:
        """Format content lines into readable text with proper line breaks."""
        if not content_lines:
            return ""

        formatted = []
        prev_was_empty = False

        for line in content_lines:
            original_line = line
            line = line.strip()

            if not line:
                if not prev_was_empty:
                    formatted.append("")
                    prev_was_empty = True
                continue

            prev_was_empty = False

            if " | " in line:
                parts = [p.strip() for p in line.split(" | ") if p.strip()]
                for part in parts:
                    if part:
                        formatted.append(part)
            else:
                if line.startswith("| "):
                    line = line[2:].strip()

                if line.startswith("*") and not line.startswith("* "):
                    line = "* " + line[1:].lstrip()
                elif line.startswith("-") and not line.startswith("- "):
                    line = "- " + line[1:].lstrip()
                elif line.startswith("+") and not line.startswith("+ "):
                    line = "+ " + line[1:].lstrip()

                formatted.append(line)

        while formatted and not formatted[-1]:
            formatted.pop()

        return "\n".join(formatted)

    for line in lines:
        original_line = line
        line = line.strip()

        if not line:
            if current_section and current_content_lines:
                if current_content_lines and current_content_lines[-1].strip():
                    current_content_lines.append("")
            continue

        is_section_header = line.startswith("###") or (
            line.startswith("##")
            and any(
                keyword in line.upper()
                for keyword in [
                    "PERSONAL INFORMATION",
                    "EDUCATION",
                    "WORK EXPERIENCE",
                    "EXPERIENCE",
                    "SKILLS",
                    "ADDITIONAL INFORMATION",
                ]
            )
        )

        if is_section_header:
            if current_section and current_content_lines:
                content = format_content(current_content_lines)
                csv_data.append({"Section": current_section, "Content": content})

            current_section = clean_section_name(original_line)
            current_content_lines = []
        elif current_section:
            current_content_lines.append(original_line)

    if current_section and current_content_lines:
        content = format_content(current_content_lines)
        csv_data.append({"Section": current_section, "Content": content})

    if not csv_data:
        csv_data = [{"Section": "Full Analysis", "Content": result}]

    with open(output_path, "w", newline="", encoding="utf-8") as csvfile:
        fieldnames = ["Section", "Content"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for row in csv_data:
            writer.writerow(row)


def process_pdf_resumes(
    resumes_dir: Path = Path("resumes"), output_dir: Path = Path("output")
) -> None:
    """
    Process all PDF resumes in a directory and save results to CSV files.

    Args:
        resumes_dir: Directory containing PDF resume files
        output_dir: Directory where CSV output files will be saved
    """
    resumes_dir = Path(resumes_dir)
    output_dir = Path(output_dir)

    if not resumes_dir.exists():
        print(f"Resumes directory not found: {resumes_dir}")
        print(f"Please create the directory and add PDF resume files.")
        return

    pdf_files = list(resumes_dir.glob("*.pdf"))

    if not pdf_files:
        print(f"No PDF files found in {resumes_dir}")
        return

    print(f"Found {len(pdf_files)} PDF file(s) to process...")

    agent_handler = ResumeAnalyzerAgent()
    task_handler = ResumeAnalyzerTask()
    analyzer_agent = agent_handler.create_agent()

    for pdf_path in pdf_files:
        print(f"\nProcessing: {pdf_path.name}")

        try:
            resume_content = extract_text_from_pdf(pdf_path)

            if not resume_content.strip():
                print(f"  Warning: No text extracted from {pdf_path.name}")
                continue

            print(f"  Extracted {len(resume_content)} characters from PDF")

            analysis_task = task_handler.create_analysis_task(
                agent=analyzer_agent, resume_content=resume_content
            )

            crew = Crew(
                agents=[analyzer_agent],
                tasks=[analysis_task],
                verbose=True,
            )

            print(f"  Running analysis...")
            result = crew.kickoff()
            print("➡ src/main.py:219 result:", str(result))

            csv_filename = pdf_path.stem + "_analysis.csv"
            csv_output_path = output_dir / csv_filename

            save_result_to_csv(str(result), csv_output_path)
            print(f"  ✓ Analysis saved to: {csv_output_path}")

        except Exception as e:
            print(f"  ✗ Error processing {pdf_path.name}: {str(e)}")
            continue

    print(f"\n✓ Processing complete! Results saved in {output_dir}")


def main() -> None:
    """
    Main function to orchestrate resume analysis from PDF files using CrewAI.
    Processes all PDF files in the 'resumes' directory and saves results to CSV files
    in the 'output' directory.
    """
    resumes_directory = Path("dataset")
    output_directory = Path("result")

    process_pdf_resumes(resumes_dir=resumes_directory, output_dir=output_directory)


if __name__ == "__main__":
    main()
