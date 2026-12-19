# Travel Policy RAG (Demo Project)
This a small demonstration of Retrieval-Augmented Generation (RAG) 
involves a customer asking a question about a travel agency’s policies. 
The system provides a concise response based on the policy text, including citations for reference. 
If the policies don’t cover the question, the system politely declines to provide an answer and instead suggests 
exploring other resources.

```mermaid
flowchart LR
    A[policies/*.md] --> B[Heading-aware chunker]
    B --> C[Embedder<br/>TF-IDF or dense]
    C --> D[(In-memory<br/>vector store)]
    Q[Question] --> E[Embed + top-k search]
    D --> E
    E --> F{Relevance gate}
    F -- not relevant --> R[Refuse, no LLM call]
    F -- relevant --> G[Generator<br/>Claude or extractive]
    G --> H[Answer + citations]
```

# Project structure
Demo files to demonstrate the made up travel agency policy

* `data/uploads/pdf`
