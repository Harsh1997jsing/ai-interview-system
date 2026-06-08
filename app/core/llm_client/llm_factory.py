


class LLMFactory:

    @staticmethod
    def get(provider):

        if provider == "openai":
            return OpenAIClient(API_KEY)

        elif provider == "claude":
            return ClaudeClient(API_KEY)

        elif provider == "gemini":
            return GeminiClient(API_KEY)

        raise ValueError("Unknown provider")