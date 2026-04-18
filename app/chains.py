import os
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException
from dotenv import load_dotenv

load_dotenv()


class Chain:
    def __init__(self):
        self.llm = ChatGroq(
            temperature=0,
            groq_api_key=os.getenv("GROQ_API_KEY"),
            model_name=os.getenv("MODEL_NAME", "llama3-70b-8192")
        )

    def extract_jobs(self, cleaned_text):
        prompt_extract = PromptTemplate.from_template(
            """
### SCRAPED TEXT FROM WEBSITE:
{page_data}

### INSTRUCTION:
You are an information extraction system.

Extract job posting details from the above text.

Return ONLY a valid JSON object with:
- role
- experience
- skills
- description

### RULES:
- Output MUST be valid JSON
- No markdown or extra text
- If missing, return "Not specified"
- skills must be a list

### OUTPUT FORMAT:
{{
  "role": "",
  "experience": "",
  "skills": [],
  "description": ""
}}
"""
        )

        chain_extract = prompt_extract | self.llm
        res = chain_extract.invoke({'page_data': cleaned_text})

        try:
            json_parser = JsonOutputParser()
            res = json_parser.parse(res.content)
        except OutputParserException:
            raise OutputParserException("Context too big. Unable to parse jobs.")

        return res if isinstance(res, list) else [res]

    def write_mail(self, job, links):
        prompt_email = PromptTemplate.from_template(
            """
### JOB DESCRIPTION:
{job_description}

### INSTRUCTION:
You are a software developer applying for this role.

Write a short, natural cold email to the hiring manager.

### STRICT RULES:
- Only mention skills relevant to the job
- Only include project links if they match the job tech stack
- If a relevant project link is provided, you MUST include exactly one link in the email
- If no strong match exists, skip links
- Do NOT assume years of experience
- Do NOT invent any project or experience
- When mentioning a project, briefly describe it and include the link in the same sentence
- Keep it concise (100–120 words)

### HUMANIZATION RULES:
- Start with a natural, context-based opening that references the role or company
- Do NOT start abruptly with skills
- Avoid phrases like "I am excited" or "I am confident in my ability"
- Use simple, clear language
- Include 1 real project mention (from provided links)
- Keep tone natural and slightly conversational
- Avoid overly polished or robotic phrasing
- End confidently but not passively
- End the email with a proper closing like "Best," followed by "[Your Name]"
- Avoid passive endings like "looking forward to discussing"
- Place the project link in a clean, separate sentence for better readability
- Avoid endings like "I'm interested in discussing"
- Avoid generic phrases like "I believe I can contribute"
- When mentioning a project, describe what was built naturally
- Avoid endings like "I look forward to discussing my qualifications"
- Use a simple, confident closing (e.g., "I'd be glad to contribute")
- Avoid phrases like "which can be found at" — use "You can view it here"
- Prefer "Best" instead of "Best Regards"

### OUTPUT FORMAT:
- First line MUST be a subject line starting with "Subject:"
- Then add a greeting (e.g., "Hi Hiring Manager,")
- Then the email body
- Then closing:
  Best,
  [Your Name]
- No extra text outside email

### PROJECT LINKS:
{link_list}

### EMAIL:
"""
        )

        chain_email = prompt_email | self.llm

        res = chain_email.invoke({
            "job_description": str(job),
            "link_list": links
        })

        return res.content


if __name__ == "__main__":
    print(os.getenv("GROQ_API_KEY"))