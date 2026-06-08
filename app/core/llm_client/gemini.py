class GeminiClient(BaseLLM):

    def __init__(self, api_key):
        self.client = genai.Client(
            api_key=api_key
        )

    def chat(self, messages):

        prompt = messages[-1]["content"]

        response = self.client.models.generate_content(
            model="gemini-2.5-pro",
            contents=prompt
        )

        return response.text