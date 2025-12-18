class AIClient:
    """
    Simple AI client abstraction.
    In a real system this would call an external LLM service.
    """

    def ask_document_question(self, *, document_text: str, question: str) -> str:
        # Placeholder implementation for now.
        return f"AI response based on document length={len(document_text)} and question: {question}"


ai_client = AIClient()


