'''wrap a the retriever as a tool for agent'''

from langchain.tools import tool 
def create_search_tool(retriever):
    '''Create a search tool using the provided retriever.'''

    @tool("search", return_direct=True, description="useful for when you need to answer questions about the documents")
    def search_hr_policy(query: str):
        '''Search the documents using the retriever and return the results.'''

        # Use the retriever to get relevant documents based on the query
        results = retriever.invoke(query)
        
        # Format the results for output
        formatted_results = "\n\n".join(chunk.page_content for chunk in results)
        
        return formatted_results

    return search_hr_policy