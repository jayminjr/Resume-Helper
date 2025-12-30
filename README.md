# Resume Helper

An AI-powered resume analysis tool that automatically extracts and structures information from PDF resumes using CrewAI. The tool processes resume PDFs and generates structured CSV outputs containing key information such as personal details, education, work experience, skills, and more.

## Features

- 🤖 **AI-Powered Analysis**: Uses CrewAI agents with LLM to intelligently extract resume information
- 📄 **PDF Processing**: Automatically extracts text from PDF resume files
- 📊 **Structured Output**: Generates organized CSV files with categorized resume sections
- 🔄 **Batch Processing**: Processes multiple resumes in a single run
- ⚙️ **Configurable LLM**: Supports any LLM via environment variables (Ollama, OpenAI, etc.)

## Project Structure

```
Resume-Helper/
├── src/
│   ├── agents.py      # CrewAI agent definitions
│   ├── tasks.py       # Task definitions for resume analysis
│   └── main.py        # Main entry point and PDF processing logic
├── dataset/           # Input directory for PDF resumes
├── result/            # Output directory for CSV analysis files
├── requirements.txt   # Python dependencies
└── README.md         # This file
```

## Prerequisites

- Python 3.8 or higher
- An LLM service (Ollama, OpenAI, Anthropic, etc.)
  - For local development, you can use [Ollama](https://ollama.ai/)

## Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Resume-Helper
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory or export environment variables:

```bash
# For Ollama (local)
export MODEL="ollama/llama3.2:1b"
export BASE_URL="http://localhost:11434"

# For OpenAI
# export MODEL="gpt-4"
# export BASE_URL="https://api.openai.com/v1"

# For Anthropic
# export MODEL="claude-3-opus-20240229"
# export BASE_URL="https://api.anthropic.com"
```

**Note**: Make sure your LLM service is running and accessible at the specified `BASE_URL`.

### 5. Prepare Resume Files

Place your PDF resume files in the `dataset/` directory:

```bash
mkdir -p dataset
# Copy your PDF resumes to the dataset/ directory
```

## Usage

### Basic Usage

Run the main script to process all PDF files in the `dataset/` directory:

```bash
python src/main.py
```

The script will:
1. Scan the `dataset/` directory for PDF files
2. Extract text from each PDF
3. Analyze each resume using the AI agent
4. Generate CSV files in the `result/` directory

### Output Format

Each processed resume generates a CSV file named `{resume_name}_analysis.csv` in the `result/` directory. The CSV contains structured sections:

- **Personal Information**: Name, email, phone, address, LinkedIn, etc.
- **Education**: Degrees, institutions, graduation dates, majors, GPA
- **Work Experience**: Job titles, companies, dates, responsibilities, technologies
- **Skills**: Technical skills, programming languages, tools, soft skills
- **Additional Information**: Certifications, awards, projects, languages

## Example

```bash
# Ensure your LLM service is running (e.g., Ollama)
ollama serve

# Set environment variables
export MODEL="ollama/llama3.2:1b"
export BASE_URL="http://localhost:11434"

# Run the analysis
python src/main.py
```

Output:
```
Found 1 PDF file(s) to process...

Processing: Jaymin_Patel_Resume.pdf
  Extracted 2543 characters from PDF
  Running analysis...
  ✓ Analysis saved to: result/Jaymin_Patel_Resume_analysis.csv

✓ Processing complete! Results saved in result
```

## Configuration

### Changing Input/Output Directories

Edit the `main()` function in `src/main.py`:

```python
resumes_directory = Path("dataset")  # Change input directory
output_directory = Path("result")    # Change output directory
```

### Customizing the Agent

Modify the agent's role, goal, and backstory in `src/agents.py` to customize the analysis behavior.

## Dependencies

- **crewai** (1.7.0): AI agent framework for orchestration
- **pdfplumber** (0.11.8): PDF text extraction
- **black** (25.12.0): Code formatter