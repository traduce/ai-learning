"""
Labeled evaluation set for the RAG pipeline (30 questions).

Each case has:
  id        short label used in reports
  category  "single" (one document), "multi" (needs both documents) or "unrelated"
  question  what we ask the RAG system
  expected  the evidence retrieval must find. Each item names the chunk "source"
            ("Java" or "Python", as stored in chunk metadata) and "keywords" that
            must appear in one retrieved chunk from that source.
            An empty list means nothing relevant exists: the system should say
            "I don't know".
  answer    the reference answer, for reading results and future correctness checks

Keywords are short phrases copied from data/java.txt and data/python.txt, so they
still match if the chunk size or overlap changes.
"""

evaluation_cases = [
    # ---------- data/java.txt (stored with source "Java") ----------
    {
        "id": "J01", "category": "single",
        "question": "How does Spring Boot manage application components?",
        "expected": [{"source": "Java", "keywords": ["dependency injection"]}],
        "answer": "Spring Boot uses dependency injection to manage components such as services, repositories and controllers.",
    },
    {
        "id": "J02", "category": "single",
        "question": "Why is constructor injection useful in Spring Boot?",
        "expected": [{"source": "Java", "keywords": ["constructor injection", "easier to test"]}],
        "answer": "It makes dependencies explicit and generally makes classes easier to test.",
    },
    {
        "id": "J03", "category": "single",
        "question": "What is Apache Kafka?",
        "expected": [{"source": "Java", "keywords": ["distributed event streaming platform"]}],
        "answer": "Apache Kafka is a distributed event streaming platform.",
    },
    {
        "id": "J04", "category": "single",
        "question": "How do producers and consumers work in Kafka?",
        "expected": [{"source": "Java", "keywords": ["publish records to topics"]}],
        "answer": "Producers publish records to topics, and consumers subscribe to those topics.",
    },
    {
        "id": "J05", "category": "single",
        "question": "What is Kafka commonly used for?",
        "expected": [{"source": "Java", "keywords": ["asynchronous communication"]}],
        "answer": "Asynchronous communication between services and processing high-volume event streams.",
    },
    {
        "id": "J06", "category": "single",
        "question": "What does a Kubernetes Deployment describe?",
        "expected": [{"source": "Java", "keywords": ["desired number"]}],
        "answer": "The desired number of application replicas.",
    },
    {
        "id": "J07", "category": "single",
        "question": "What do Kubernetes Services provide?",
        "expected": [{"source": "Java", "keywords": ["stable network access"]}],
        "answer": "Stable network access to workloads.",
    },
    {
        "id": "J08", "category": "single",
        "question": "What can JSON Web Tokens carry between systems?",
        "expected": [{"source": "Java", "keywords": ["authorization claims"]}],
        "answer": "Authentication and authorization claims.",
    },
    {
        "id": "J09", "category": "single",
        "question": "Where do clients usually send a JWT when calling a REST API?",
        "expected": [{"source": "Java", "keywords": ["Authorization header"]}],
        "answer": "In the Authorization header.",
    },
    {
        "id": "J10", "category": "single",
        "question": "What must a server do before trusting the claims in a token?",
        "expected": [{"source": "Java", "keywords": ["validates a token"]}],
        "answer": "It must validate the token first.",
    },
    {
        "id": "J11", "category": "single",
        "question": "What is Retrieval-Augmented Generation?",
        "expected": [{"source": "Java", "keywords": ["combines information retrieval"]}],
        "answer": "RAG combines information retrieval with language-model generation.",
    },
    {
        "id": "J12", "category": "single",
        "question": "In RAG, how are relevant chunks found for a user's question?",
        "expected": [{"source": "Java", "keywords": ["semantic similarity"]}],
        "answer": "The question is embedded and semantic similarity is used to retrieve relevant chunks.",
    },
    {
        "id": "J13", "category": "single",
        "question": "What is an embedding?",
        "expected": [{"source": "Java", "keywords": ["numerical vector representation"]}],
        "answer": "A numerical vector representation of content such as text.",
    },
    {
        "id": "J14", "category": "single",
        "question": "Which method can be used to compare embedding vectors?",
        "expected": [{"source": "Java", "keywords": ["cosine similarity"]}],
        "answer": "Cosine similarity.",
    },
    {
        "id": "J15", "category": "single",
        "question": "Why should a RAG system retrieve the top K results?",
        "expected": [{"source": "Java", "keywords": ["top K results"]}],
        "answer": "So it does not rely on only one document.",
    },
    {
        "id": "J16", "category": "single",
        "question": "What does a similarity threshold do in a RAG system?",
        "expected": [{"source": "Java", "keywords": ["filter weak matches"]}],
        "answer": "It filters weak matches before context is sent to the language model.",
    },
    {
        "id": "J17", "category": "single",
        "question": "Should a similarity threshold be treated as a universal constant?",
        "expected": [{"source": "Java", "keywords": ["universal constant"]}],
        "answer": "No. It depends on the embedding model, corpus, query distribution and evaluation results, and should be tuned.",
    },
    {
        "id": "J18", "category": "single",
        "question": "What different jobs do the embedding model and the generative model do in a RAG pipeline?",
        "expected": [{"source": "Java", "keywords": ["used for retrieval"]}],
        "answer": "The embedding model is used for retrieval; the generative model produces the natural-language response.",
    },

    # ---------- data/python.txt (stored with source "Python") ----------
    {
        "id": "P01", "category": "single",
        "question": "What is a Python list?",
        "expected": [{"source": "Python", "keywords": ["ordered and mutable"]}],
        "answer": "An ordered and mutable collection that can contain multiple values.",
    },
    {
        "id": "P02", "category": "single",
        "question": "How does a Python dictionary store data?",
        "expected": [{"source": "Python", "keywords": ["key-value pairs"]}],
        "answer": "As key-value pairs.",
    },
    {
        "id": "P03", "category": "single",
        "question": "How do you create a function in Python?",
        "expected": [{"source": "Python", "keywords": ["def keyword"]}],
        "answer": "With the def keyword.",
    },
    {
        "id": "P04", "category": "single",
        "question": "How does Python define blocks of code?",
        "expected": [{"source": "Python", "keywords": ["indentation"]}],
        "answer": "With indentation instead of curly braces.",
    },
    {
        "id": "P05", "category": "single",
        "question": "Which built-in data structures does Python support?",
        "expected": [{"source": "Python", "keywords": ["tuples, sets"]}],
        "answer": "Lists, tuples, sets and dictionaries.",
    },
    {
        "id": "P06", "category": "single",
        "question": "What tool installs external libraries in Python?",
        "expected": [{"source": "Python", "keywords": ["pip package manager"]}],
        "answer": "The pip package manager.",
    },
    {
        "id": "P07", "category": "single",
        "question": "Why do developers use Python virtual environments?",
        "expected": [{"source": "Python", "keywords": ["isolate project dependencies"]}],
        "answer": "To isolate project dependencies from other Python projects.",
    },

    # ---------- multi-document: needs both files ----------
    {
        "id": "M01", "category": "multi",
        "question": "Which keyword creates a Python function, and what does a Kubernetes Deployment describe?",
        "expected": [
            {"source": "Python", "keywords": ["def keyword"]},
            {"source": "Java", "keywords": ["desired number"]},
        ],
        "answer": "The def keyword creates a Python function; a Deployment describes the desired number of replicas.",
    },
    {
        "id": "M02", "category": "multi",
        "question": "What is a Python dictionary, and where are JWTs usually sent when calling REST APIs?",
        "expected": [
            {"source": "Python", "keywords": ["key-value pairs"]},
            {"source": "Java", "keywords": ["Authorization header"]},
        ],
        "answer": "A dictionary stores key-value pairs; JWTs are usually sent in the Authorization header.",
    },

    # ---------- unrelated: the answer is not in the documents ----------
    {
        "id": "U01", "category": "unrelated",
        "question": "What is the capital of France?",
        "expected": [],
        "answer": "I don't know",
    },
    {
        "id": "U02", "category": "unrelated",
        "question": "How do I bake sourdough bread?",
        "expected": [],
        "answer": "I don't know",
    },
    {
        "id": "U03", "category": "unrelated",
        "question": "Who won the 2022 FIFA World Cup?",
        "expected": [],
        "answer": "I don't know",
    },
]
