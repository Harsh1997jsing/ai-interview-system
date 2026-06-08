"""Extract skills, experience, and projects from resume."""

# extract main sections handings for regex parsing

# metadata:
#   - name: ResumeParserAgent
#   - experience: 1 year
#   - skills: resume parsing, natural language processing, information extraction
#   - city: N/A
#   - country: N/A
#   - code_language: Python
#   - candidate_id: N/A
#   - projects: score based on resume and experience, meaningful project 1 line description.


class resume_parser_state:
    status = "RUNNING"
    next_step = "EXTRACTING_TEXT"
    current_step = "EXTRACTING_TEXT"
    candidate_id = ""
    resume_text = ""
    skills = []
    experience = []
    projects = []

class ResumeParserAgent:
    def __init__(self, llm, tools):
        self.llm = llm
        self.tools = tools

    def extract_text_from_resume(self, state, resume_file):
        # Use the appropriate tool to extract text from the resume file based on its format (PDF, DOCX, etc.)
        text = self.tools["file_parser"].extract_text(resume_file)
        state.resume_text = text
        return text

    def parse_resume(self, state, resume_text):
        # Use the LLM to extract skills, experience, and projects from the resume text
        result = self.llm.invoke(resume_text)
        skills = result.get("skills", [])
        experience = result.get("experience", [])
        projects = result.get("projects", [])
        state.skills = skills
        state.experience = experience
        state.projects = projects
        return {
            "skills": skills,
            "experience": experience,
            "projects": projects
        }
    
    def add_db_entry(self, state):
        # Use the appropriate tool to add the extracted resume data into the database
        self.tools["database"].add_entry({
            "resume_text": state.resume_text,
            "skills": state.skills,
            "experience": state.experience,
            "projects": state.projects
        })
        state.status = "COMPLETED"
        return state
    
    def vectorize_resume(self, state):
        # Use the appropriate tool to vectorize the resume data for similarity search
        vector = self.tools["vectorizer"].vectorize({
            "candidate_id": state.candidate_id,
            "resume_text": state.resume_text,
            "skills": state.skills,
            "experience": state.experience,
            "projects": state.projects
        })
        self.tools["vector_database"].add_vector(vector)
        return vector
    

