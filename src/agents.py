import os
from crewai import Agent, LLM


class ResumeAnalyzerAgent:
    """Agent responsible for analyzing and extracting information from resumes."""

    def __init__(self):
        """
        Initialize the Resume Analyzer Agent.
        """
        model = os.getenv("MODEL")
        base_url = os.getenv("BASE_URL")
        self._llm = LLM(model=model, base_url=base_url)

    def create_agent(self) -> Agent:
        """
        Create and return a configured resume analyzer agent.

        Returns:
            Agent: Configured CrewAI agent for resume analysis
        """
        return Agent(
            role="Senior Resume Analyst",
            goal="Extract and structure all relevant information from resumes with high accuracy and attention to detail",
            backstory=(
                "You are an experienced HR professional and resume analyst with expertise in "
                "parsing and extracting structured information from various resume formats. "
                "You excel at identifying key details including contact information, education, "
                "work experience, skills, and other relevant qualifications. Your analysis is "
                "thorough, accurate, and well-organized."
            ),
            verbose=True,
            llm=self._llm,
        )
