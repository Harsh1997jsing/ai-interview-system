class OpenAIClient(BaseLLM):

    def __init__(self, api_key):
        self.client = OpenAI(api_key=api_key)

    def chat(self, messages):
        response = self.client.chat.completions.create(
            model="gpt-5.5",
            messages=messages
        )

        return response.choices[0].message.content