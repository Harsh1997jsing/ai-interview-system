


class RecruitmentState:
    job_description = ""
    requirements = []
    sql_query = ""
    employee_profiles = []
    questions_for_human = []
    questions_for_vector_db = []
    human_in_loop = False
    status: str = "RUNNING"


# tool needed - vectore database, database connection, human input interface
# code refinement - add more details to the state, such as the current step of the process, and any intermediate results that may be useful for debugging or analysis.
# database schema - pass into tools, and also use in the LLM prompt to generate SQL query, such as the table name, column names, etc.   

class RecruitmentAgent:
    def __init__(self, llm, tools):
        self.llm = llm
        self.tools = tools

    def requirement_analysis(self, state: RecruitmentState):
        # Analyze the job description and extract key requirements
        """Use the LLM to analyze the job description and extract key requirements.
        if need required take human in loop, otherwise return the requirements.

        Args:
            job_description (str): The job description to analyze.

        Returns:
            list: A list of extracted requirements.
            sql_query: A SQL query to extract resume metadata.
            questions_for_human: A list of questions to ask the human if needed.
            questions_for_vector_db: A list of questions to extract the best resume from the vector database.

        """
        result = self.llm.invoke(state.job_description)
        state.requirements = result.get("requirements", [])
        state.sql_query = result.get("sql_query", "")
        state.questions_for_human = result.get("questions_for_human", [])
        state.questions_for_vector_db = result.get("questions_for_vector_db", [])
        state.human_in_loop = result.get("human_in_loop", False)

        if state.human_in_loop:
            state.status = "WAITING_FOR_HUMAN_INPUT"
            # Database connection and vector database query will be handled in the main loop of the agent, waiting for human input if needed.
            return state

        return state

    def metadata_filtering(self, state: RecruitmentState, candidate_profiles, requirements):
        # Filter candidate profiles based on the extracted requirements

        db_filtered_candidates = self.tools["database"].query(candidate_profiles, requirements)
        filtered_candidates = self.llm.filter_candidates(db_filtered_candidates, requirements)
        if not filtered_candidates:
            state.status = "NO_CANDIDATES_FOUND"
            return state
        
        state.status = "CANDIDATES_FILTERED"
        state.employee_profiles = filtered_candidates
        return state

    def vector_similarity_filtering(self, state: RecruitmentState, candidate_profiles, requirements):
        # Further filter candidates based on vector similarity to the requirements

        filtered_candidates = self.llm.vector_similarity_filter(candidate_profiles, requirements)
        if not filtered_candidates:
            state.status = "NO_CANDIDATES_FOUND"
            return state
        
        state.status = "CANDIDATES_FILTERED"
        state.employee_profiles = filtered_candidates
        return state

    def candidate_ranking(self, state: RecruitmentState, filtered_candidates, requirements):
        # Rank the filtered candidates based on their fit for the job requirements

        ranked_candidates = self.llm.rank_candidates(filtered_candidates, requirements)
        state.employee_profiles = ranked_candidates
        state.status = "CANDIDATES_RANKED"
        return state