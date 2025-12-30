from textwrap import dedent
from crewai import Task

from crewai import Agent


class ResumeAnalyzerTask:
    """Task for analyzing resumes and extracting structured information."""

    def create_analysis_task(self, agent: Agent, resume_content: str) -> Task:
        """
        Create a task for analyzing resume content and extracting structured information.

        Args:
            agent: The agent that will perform the analysis
            resume_content: The raw resume text content to analyze

        Returns:
            Task: Configured CrewAI task for resume analysis
        """
        task_description = dedent(
            f"""
            Analyze the provided resume content and extract all relevant information in a structured format.
            
            RESUME CONTENT:
            {resume_content}
            
            EXTRACTION REQUIREMENTS:
            Extract the following information sections if available:
            
            1. PERSONAL INFORMATION:
               - Full Name
               - Email Address
               - Phone Number
               - Physical Address/Location
               - LinkedIn Profile (if mentioned)
               - Personal Website/Portfolio (if mentioned)
            
            2. EDUCATION:
               - Degree(s) obtained
               - Institution names
               - Graduation dates or years
               - Field of study/Major
               - GPA or academic honors (if mentioned)
            
            3. WORK EXPERIENCE:
               - Job titles
               - Company names
               - Employment dates (start and end)
               - Key responsibilities and achievements
               - Technologies/tools used
            
            4. SKILLS:
               - Technical skills
               - Programming languages
               - Software/tools proficiency
               - Soft skills (if mentioned)
            
            5. ADDITIONAL INFORMATION:
               - Certifications
               - Awards and achievements
               - Projects
               - Languages spoken
               - Any other relevant qualifications
            
            OUTPUT FORMAT:
            - Organize information in clear, labeled sections
            - Use bullet points for lists
            - Include dates in a consistent format (YYYY-MM or YYYY)
            - If any section is not available, clearly state "Not provided"
            - Maintain accuracy and avoid inferring information not explicitly stated
        """
        ).strip()

        expected_output = (
            "A comprehensive, well-structured analysis of the resume containing all extracted "
            "information organized into clear sections: Personal Information, Education, "
            "Work Experience, Skills, and Additional Information. Each section should be "
            "clearly labeled with bullet points for easy reading. Missing information should "
            "be explicitly marked as 'Not provided'."
        )

        return Task(
            description=task_description,
            expected_output=expected_output,
            agent=agent,
        )
