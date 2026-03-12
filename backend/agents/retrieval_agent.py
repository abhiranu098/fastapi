class RetrievalAgent:

    def run(self, query):

        from rag.vectordb import load_vector_db

        vectordb = load_vector_db()

        retriever = vectordb.as_retriever()

        docs = retriever.get_relevant_documents(query)

        return docs