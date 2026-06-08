"""Manages Q&A flow during interview."""





class InterviewConductorAgent:
    def __init__(self, llm, tools):
        self.llm = llm
        self.tools = tools

    def conduct_interview(self, state, candidate_profile):
        # Use the LLM to generate interview questions based on the candidate profile and job requirements
        questions = self.llm.generate_interview_questions(candidate_profile)
        state.interview_questions = questions
        state.status = "INTERVIEW_QUESTIONS_GENERATED"
        return state

    def evaluate_candidate_responses(self, state, candidate_responses):
        # Use the LLM to evaluate the candidate's responses to the interview questions
        evaluation = self.llm.evaluate_responses(candidate_responses)
        state.interview_evaluation = evaluation
        state.status = "CANDIDATE_EVALUATED"
        return state
    
    def make_deep_dive_questions(self, state, candidate_profile):
        # Use the LLM to generate deep dive questions based on the candidate's profile and previous responses
        deep_dive_questions = self.llm.generate_deep_dive_questions(candidate_profile)
        state.deep_dive_questions = deep_dive_questions
        state.status = "DEEP_DIVE_QUESTIONS_GENERATED"
        return state