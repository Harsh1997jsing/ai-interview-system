class ClaudeClient(BaseLLM):

    def __init__(self, api_key):
        self.client = anthropic.Anthropic(
            api_key=api_key
        )

    def chat(self, messages):

        prompt = messages[-1]["content"]

        response = self.client.messages.create(
            model="claude-sonnet",
            max_tokens=2000,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.content[0].text