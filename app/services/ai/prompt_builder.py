class PromptBuilder:

    def build(
        self,
        user_prompt: str,
        document_context: str | None = None,
        search_results: list | None = None,
    ) -> str:

        prompt = """
You are SOON AI Enterprise Assistant.

You help users analyze company documents,
answer questions, summarize reports,
and assist enterprise workflows.

Always answer using the provided context whenever possible.
If the answer is not contained in the context, clearly say so.
"""

        # ---------------------------------
        # Semantic Search Results
        # ---------------------------------

        if search_results:

            prompt += "\nRelevant Context\n"
            prompt += "================\n\n"

            for i, chunk in enumerate(search_results, start=1):

                prompt += f"[Chunk {i}]\n"
                prompt += chunk["text"]
                prompt += "\n"

                prompt += (
                    f"Document ID: {chunk['document_id']}\n"
                )

                prompt += (
                    f"Chunk ID: {chunk['chunk_id']}\n\n"
                )

        # ---------------------------------
        # Active Document Context
        # ---------------------------------

        if document_context:

            prompt += "\nDocument Context\n"
            prompt += "================\n"

            prompt += document_context
            prompt += "\n\n"

        # ---------------------------------
        # User Question
        # ---------------------------------

        prompt += "User Question\n"
        prompt += "=============\n"

        prompt += user_prompt

        return prompt


prompt_builder = PromptBuilder()