from __future__ import annotations

SKILL_CATEGORIES = [
        "Languages",
        "CS Fundamentals",
        "Frameworks & Stack",
        "Data & AI",
        "Databases",
        "Cloud & DevOps",
        "Soft & Product",
    ]

INTEREST_OPTIONS = [
        "Distributed Systems",
        "Generative AI & LLMs",
        "Full-Stack Product Engineering",
        "Cloud Infrastructure & DevOps",
        "Data Engineering & Analytics",
        "Machine Learning & Deep Learning",
        "Frontend & Design Systems",
        "Cybersecurity & AppSec",
        "Mobile Engineering",
        "Product Strategy & Growth",
        "FinTech & Payments",
        "Open Source & Developer Tools",
    ]

COMPANY_TIERS = {
        "faang": {
            "id": "faang",
            "label": "FAANG / Big Tech",
            "description": "High bar on DSA, scalability, system design, and structured behavioral impact.",
            "level_boost": 1,
            "dsa_weight": 0.45,
            "design_weight": 0.25,
            "domain_weight": 0.15,
            "behavioral_weight": 0.15,
        },
        "startup": {
            "id": "startup",
            "label": "High-Growth Startup",
            "description": "Values shipping speed, end-to-end ownership, product sense, and practical coding.",
            "level_boost": 0,
            "dsa_weight": 0.25,
            "design_weight": 0.20,
            "domain_weight": 0.35,
            "behavioral_weight": 0.20,
        },
        "enterprise": {
            "id": "enterprise",
            "label": "Enterprise / MNC Placement",
            "description": "Balanced focus on core CS fundamentals, primary stack fluency, SQL, and teamwork.",
            "level_boost": 0,
            "dsa_weight": 0.35,
            "design_weight": 0.15,
            "domain_weight": 0.30,
            "behavioral_weight": 0.20,
        },
        "research": {
            "id": "research",
            "label": "AI / Research Lab",
            "description": "Deep emphasis on math, ML internals, experimentation, papers, and clean implementation.",
            "level_boost": 1,
            "dsa_weight": 0.25,
            "design_weight": 0.20,
            "domain_weight": 0.40,
            "behavioral_weight": 0.15,
        },
    }

SKILL_CATALOG: dict[str, dict] = {
        "Python": {
            "category": "Languages",
            "aliases": ["python", "python3", "py"],
            "hours_per_level": 14,
            "resources": [
                {"title": "Official Python Tutorial & Fluent Python", "type": "Book/Docs", "url": "https://docs.python.org/3/tutorial/"},
                {"title": "Real Python Idiomatic Patterns", "type": "Guide", "url": "https://realpython.com/"},
            ],
        },
        "Java": {
            "category": "Languages",
            "aliases": ["java", "java 17", "java 11", "jdk"],
            "hours_per_level": 18,
            "resources": [
                {"title": "Effective Java & Dev.java Guides", "type": "Docs", "url": "https://dev.java/learn/"},
            ],
        },
        "C++": {
            "category": "Languages",
            "aliases": ["c++", "cpp", "c++17", "c++20", "stl"],
            "hours_per_level": 20,
            "resources": [
                {"title": "LearnCpp & C++ Reference", "type": "Docs", "url": "https://www.learncpp.com/"},
            ],
        },
        "JavaScript": {
            "category": "Languages",
            "aliases": ["javascript", "js", "es6", "es2022", "ecmascript"],
            "hours_per_level": 15,
            "resources": [
                {"title": "JavaScript.info Deep Dive", "type": "Interactive", "url": "https://javascript.info/"},
            ],
        },
        "TypeScript": {
            "category": "Languages",
            "aliases": ["typescript", "ts"],
            "hours_per_level": 12,
            "resources": [
                {"title": "TypeScript Handbook", "type": "Docs", "url": "https://www.typescriptlang.org/docs/"},
            ],
        },
        "Go": {
            "category": "Languages",
            "aliases": ["golang", "go lang"],
            "hours_per_level": 16,
            "resources": [
                {"title": "A Tour of Go & Effective Go", "type": "Interactive", "url": "https://go.dev/tour/"},
            ],
        },
        "SQL": {
            "category": "Databases",
            "aliases": ["sql", "tsql", "plsql", "sqlite", "mysql", "mariadb"],
            "hours_per_level": 12,
            "resources": [
                {"title": "SQLBolt & Mode SQL Analytics", "type": "Practice", "url": "https://sqlbolt.com/"},
            ],
        },
        "Data Structures & Algorithms": {
            "category": "CS Fundamentals",
            "aliases": ["dsa", "data structures", "algorithms", "leetcode", "competitive programming", "cp"],
            "hours_per_level": 28,
            "resources": [
                {"title": "NeetCode 150 Roadmap", "type": "Practice", "url": "https://neetcode.io/roadmap"},
                {"title": "Striver A2Z DSA Sheet", "type": "Practice", "url": "https://takeuforward.org/"},
            ],
        },
        "System Design": {
            "category": "CS Fundamentals",
            "aliases": ["system design", "distributed systems", "hld", "lld", "architecture", "microservices"],
            "hours_per_level": 22,
            "resources": [
                {"title": "System Design Primer", "type": "Repo", "url": "https://github.com/donnemartin/system-design-primer"},
                {"title": "Designing Data-Intensive Applications", "type": "Book", "url": "https://dataintensive.net/"},
            ],
        },
        "Operating Systems & Networks": {
            "category": "CS Fundamentals",
            "aliases": ["operating systems", "os", "computer networks", "networking", "tcp/ip", "concurrency", "multithreading"],
            "hours_per_level": 16,
            "resources": [
                {"title": "OSTEP (Operating Systems: Three Easy Pieces)", "type": "Book", "url": "https://pages.cs.wisc.edu/~remzi/OSTEP/"},
            ],
        },
        "Object-Oriented Design": {
            "category": "CS Fundamentals",
            "aliases": ["oop", "oops", "object oriented", "object-oriented", "design patterns", "solid"],
            "hours_per_level": 12,
            "resources": [
                {"title": "Refactoring Guru Design Patterns", "type": "Guide", "url": "https://refactoring.guru/design-patterns"},
            ],
        },
        "React": {
            "category": "Frameworks & Stack",
            "aliases": ["react", "reactjs", "react.js", "next.js", "nextjs", "redux"],
            "hours_per_level": 16,
            "resources": [
                {"title": "React Official Docs (react.dev)", "type": "Docs", "url": "https://react.dev/learn"},
            ],
        },
        "Node.js & Express": {
            "category": "Frameworks & Stack",
            "aliases": ["node", "nodejs", "node.js", "express", "expressjs", "nestjs", "fastify"],
            "hours_per_level": 14,
            "resources": [
                {"title": "Node.js Best Practices & Docs", "type": "Docs", "url": "https://nodejs.org/en/learn"},
            ],
        },
        "FastAPI / Django / Flask": {
            "category": "Frameworks & Stack",
            "aliases": ["fastapi", "django", "flask", "spring boot", "spring"],
            "hours_per_level": 15,
            "resources": [
                {"title": "FastAPI Official Tutorial", "type": "Docs", "url": "https://fastapi.tiangolo.com/tutorial/"},
            ],
        },
        "REST & GraphQL APIs": {
            "category": "Frameworks & Stack",
            "aliases": ["rest", "rest api", "restful", "graphql", "grpc", "api design", "openapi"],
            "hours_per_level": 10,
            "resources": [
                {"title": "RESTful API Design Best Practices", "type": "Guide", "url": "https://restfulapi.net/"},
            ],
        },
        "HTML & CSS / Tailwind": {
            "category": "Frameworks & Stack",
            "aliases": ["html", "html5", "css", "css3", "tailwind", "tailwindcss", "sass", "responsive design"],
            "hours_per_level": 10,
            "resources": [
                {"title": "MDN Web Docs & web.dev Learn CSS", "type": "Docs", "url": "https://web.dev/learn/css"},
            ],
        },
        "Testing & QA": {
            "category": "Frameworks & Stack",
            "aliases": ["pytest", "jest", "unit testing", "testing", "cypress", "playwright", "tdd", "junit"],
            "hours_per_level": 10,
            "resources": [
                {"title": "Testing Trophy & Pytest Docs", "type": "Docs", "url": "https://docs.pytest.org/"},
            ],
        },
        "PostgreSQL": {
            "category": "Databases",
            "aliases": ["postgres", "postgresql", "rdbms", "database indexing", "dbms"],
            "hours_per_level": 14,
            "resources": [
                {"title": "PostgreSQL Tutorial & Indexing Deep Dive", "type": "Docs", "url": "https://www.postgresql.org/docs/"},
            ],
        },
        "MongoDB / NoSQL": {
            "category": "Databases",
            "aliases": ["mongodb", "nosql", "dynamodb", "cassandra", "firestore"],
            "hours_per_level": 12,
            "resources": [
                {"title": "MongoDB University Free Courses", "type": "Course", "url": "https://learn.mongodb.com/"},
            ],
        },
        "Redis & Caching": {
            "category": "Databases",
            "aliases": ["redis", "caching", "memcached", "kafka", "rabbitmq", "message queues"],
            "hours_per_level": 12,
            "resources": [
                {"title": "Redis University & Caching Patterns", "type": "Docs", "url": "https://redis.io/learn/"},
            ],
        },
        "Machine Learning": {
            "category": "Data & AI",
            "aliases": ["machine learning", "ml", "scikit-learn", "sklearn", "xgboost", "supervised learning"],
            "hours_per_level": 22,
            "resources": [
                {"title": "Andrew Ng Machine Learning Specialization", "type": "Course", "url": "https://www.coursera.org/"},
                {"title": "Scikit-Learn User Guide", "type": "Docs", "url": "https://scikit-learn.org/stable/user_guide.html"},
            ],
        },
        "Deep Learning & PyTorch": {
            "category": "Data & AI",
            "aliases": ["deep learning", "pytorch", "tensorflow", "keras", "neural networks", "cnn", "transformers"],
            "hours_per_level": 24,
            "resources": [
                {"title": "Andrej Karpathy Neural Networks: Zero to Hero", "type": "Course", "url": "https://karpathy.ai/zero-to-hero.html"},
                {"title": "PyTorch 60-Minute Blitz", "type": "Docs", "url": "https://pytorch.org/tutorials/"},
            ],
        },
        "LLMs & Generative AI": {
            "category": "Data & AI",
            "aliases": ["llm", "llms", "generative ai", "genai", "rag", "langchain", "prompt engineering", "nlp", "hugging face"],
            "hours_per_level": 18,
            "resources": [
                {"title": "Hugging Face NLP & LLM Course", "type": "Course", "url": "https://huggingface.co/learn/"},
            ],
        },
        "Statistics & Probability": {
            "category": "Data & AI",
            "aliases": ["statistics", "probability", "a/b testing", "hypothesis testing", "linear algebra", "calculus"],
            "hours_per_level": 18,
            "resources": [
                {"title": "StatQuest with Josh Starmer", "type": "Video/Guide", "url": "https://statquest.org/"},
            ],
        },
        "Data Analysis & Visualization": {
            "category": "Data & AI",
            "aliases": ["pandas", "numpy", "matplotlib", "seaborn", "tableau", "power bi", "data analysis", "eda"],
            "hours_per_level": 14,
            "resources": [
                {"title": "Pandas User Guide & Kaggle Learn", "type": "Practice", "url": "https://www.kaggle.com/learn"},
            ],
        },
        "ETL & Big Data (Spark/Airflow)": {
            "category": "Data & AI",
            "aliases": ["spark", "pyspark", "airflow", "etl", "dbt", "snowflake", "data pipeline", "hadoop", "bigquery"],
            "hours_per_level": 20,
            "resources": [
                {"title": "Data Engineering Zoomcamp", "type": "Course", "url": "https://github.com/DataTalksClub/data-engineering-zoomcamp"},
            ],
        },
        "Git & GitHub": {
            "category": "Cloud & DevOps",
            "aliases": ["git", "github", "gitlab", "version control"],
            "hours_per_level": 6,
            "resources": [
                {"title": "Learn Git Branching", "type": "Interactive", "url": "https://learngitbranching.js.org/"},
            ],
        },
        "Docker & Containers": {
            "category": "Cloud & DevOps",
            "aliases": ["docker", "containers", "dockerfile", "docker-compose"],
            "hours_per_level": 12,
            "resources": [
                {"title": "Docker Official Get Started Guide", "type": "Docs", "url": "https://docs.docker.com/get-started/"},
            ],
        },
        "Kubernetes": {
            "category": "Cloud & DevOps",
            "aliases": ["kubernetes", "k8s", "helm"],
            "hours_per_level": 18,
            "resources": [
                {"title": "Kubernetes Official Tutorials", "type": "Docs", "url": "https://kubernetes.io/docs/tutorials/"},
            ],
        },
        "Cloud Platforms (AWS/GCP/Azure)": {
            "category": "Cloud & DevOps",
            "aliases": ["aws", "gcp", "azure", "cloud", "ec2", "s3", "lambda", "cloud run"],
            "hours_per_level": 18,
            "resources": [
                {"title": "AWS Skill Builder & Cloud Practitioner Labs", "type": "Labs", "url": "https://explore.skillbuilder.aws/"},
            ],
        },
        "CI/CD & Linux": {
            "category": "Cloud & DevOps",
            "aliases": ["ci/cd", "cicd", "github actions", "jenkins", "linux", "bash", "shell", "terraform", "ansible"],
            "hours_per_level": 14,
            "resources": [
                {"title": "The Missing Semester of Your CS Education", "type": "Course", "url": "https://missing.csail.mit.edu/"},
            ],
        },
        "Security & Networking": {
            "category": "Cloud & DevOps",
            "aliases": ["cybersecurity", "owasp", "appsec", "penetration testing", "iam", "oauth", "jwt", "cryptography", "wireshark"],
            "hours_per_level": 18,
            "resources": [
                {"title": "PortSwigger Web Security Academy", "type": "Labs", "url": "https://portswigger.net/web-security"},
            ],
        },
        "Product Thinking & Metrics": {
            "category": "Soft & Product",
            "aliases": ["product management", "product sense", "kpis", "user research", "roadmapping", "agile", "scrum", "analytics"],
            "hours_per_level": 14,
            "resources": [
                {"title": "Exponent PM Interview & Product Metrics Guide", "type": "Guide", "url": "https://www.tryexponent.com/"},
            ],
        },
        "Communication & Leadership": {
            "category": "Soft & Product",
            "aliases": ["leadership", "communication", "mentoring", "hackathon", "teamwork", "presentation", "technical writing"],
            "hours_per_level": 8,
            "resources": [
                {"title": "STAR Behavioral Interview Playbook", "type": "Framework", "url":
                "https://www.themuse.com/advice/star-interview-method"},
            ],
        },
    }

ALIAS_TO_SKILL: dict[str, str] = {}
for _skill_name, _meta in SKILL_CATALOG.items():
        ALIAS_TO_SKILL[_skill_name.lower()] = _skill_name
        for _alias in _meta["aliases"]:
            ALIAS_TO_SKILL[_alias.lower()] = _skill_name


ROLE_BENCHMARKS: dict[str, dict] = {
        "sde": {
            "id": "sde",
            "title": "Software Development Engineer (SDE)",
            "tagline": "Build scalable backend services, algorithms, and resilient distributed systems.",
            "interest_affinities": ["Distributed Systems", "Open Source & Developer Tools", "FinTech & Payments", "Cloud Infrastructure & DevOps"],
            "required_skills": {
                "Data Structures & Algorithms": {"weight": 18, "target_level": 4, "importance": "critical"},
                "Python": {"weight": 10, "target_level": 4, "importance": "core"},
                "Java": {"weight": 8, "target_level": 3, "importance": "core"},
                "System Design": {"weight": 14, "target_level": 3, "importance": "critical"},
                "Operating Systems & Networks": {"weight": 10, "target_level": 3, "importance": "core"},
                "Object-Oriented Design": {"weight": 8, "target_level": 4, "importance": "core"},
                "SQL": {"weight": 8, "target_level": 3, "importance": "core"},
                "PostgreSQL": {"weight": 6, "target_level": 3, "importance": "differentiator"},
                "REST & GraphQL APIs": {"weight": 7, "target_level": 3, "importance": "core"},
                "Git & GitHub": {"weight": 5, "target_level": 4, "importance": "core"},
                "Docker & Containers": {"weight": 6, "target_level": 3, "importance": "differentiator"},
                "Testing & QA": {"weight": 5, "target_level": 3, "importance": "differentiator"},
                "Redis & Caching": {"weight": 5, "target_level": 2, "importance": "differentiator"},
            },
            "dsa_topics": [
                {"topic": "Arrays, Hashing & Two Pointers", "priority": "High", "target_problems": 25},
                {"topic": "Sliding Window & Binary Search", "priority": "High", "target_problems": 20},
                {"topic": "Linked Lists, Stacks & Queues", "priority": "Medium", "target_problems": 15},
                {"topic": "Trees, Tries & Recursion", "priority": "High", "target_problems": 25},
                {"topic": "Graphs (BFS/DFS/Topological/Shortest Path)", "priority": "High", "target_problems": 25},
                {"topic": "Dynamic Programming & Greedy", "priority": "High", "target_problems": 25},
                {"topic": "Heaps & Intervals", "priority": "Medium", "target_problems": 15},
            ],
            "system_design_topics": [
                "URL Shortener & Consistent Hashing",
                "Rate Limiter (Token Bucket / Sliding Window)",
                "Distributed Cache & Write-Through/Write-Back Tradeoffs",
                "Notification / Asynchronous Job Queue Architecture",
                "SQL vs NoSQL Partitioning & Indexing Strategies",
            ],
            "interview_questions": [
                {
                    "id": "sde-1",
                    "round": "DSA / Coding",
                    "difficulty": "Medium",
                    "question": "Design an LRU Cache with O(1) get and put operations. How would you make it thread-safe in production?",
                    "hints": ["Combine a hash map with a doubly linked list", "Discuss read-write locks or sharded locks for concurrency"],
                    "rubric": ["O(1) lookup and eviction", "Proper pointer edge cases (head/tail)", "Concurrency/locking strategy"],
                },
                {
                    "id": "sde-2",
                    "round": "System Design",
                    "difficulty": "Medium",
                    "question": "Design a distributed rate limiter for an API gateway handling 50k requests/second.",
                    "hints": ["Compare Token Bucket vs Sliding Window Log/Counter", "Explain Redis atomic Lua scripts and failure modes (fail-open vs fail-closed)"],
                    "rubric": ["Algorithm choice & memory footprint", "Distributed state synchronization", "Latency & fault-tolerance tradeoffs"],
                },
                {
                    "id": "sde-3",
                    "round": "CS Fundamentals",
                    "difficulty": "Medium",
                    "question": "What happens in PostgreSQL when you add an index on a high-write table, and when does a composite index stops working?",
                    "hints": ["Discuss B-Tree structure, write amplification, and leftmost prefix rule"],
                    "rubric": ["Read vs write amplification tradeoff", "Leftmost prefix rule clarity", "Cardinality & query planner behavior"],
                },
                {
                    "id": "sde-4",
                    "round": "Object-Oriented Design",
                    "difficulty": "Medium",
                    "question": "Design the low-level classes and interfaces for a multi-floor parking lot supporting EV charging and dynamic pricing.",
                    "hints": ["Apply Strategy pattern for pricing and Factory/Composition for spot types"],
                    "rubric": ["Clean entity separation", "Extensibility via Strategy pattern", "Concurrency on spot allocation"],
                },
            ],
        },
        "fullstack": {
            "id": "fullstack",
            "title": "Full-Stack Engineer",
            "tagline": "Own end-to-end web products across interactive UIs, APIs, databases, and deployment.",
            "interest_affinities": ["Full-Stack Product Engineering", "Frontend & Design Systems", "FinTech & Payments", "Open Source & Developer Tools"],
            "required_skills": {
                "JavaScript": {"weight": 12, "target_level": 4, "importance": "critical"},
                "TypeScript": {"weight": 11, "target_level": 3, "importance": "critical"},
                "React": {"weight": 14, "target_level": 4, "importance": "critical"},
                "HTML & CSS / Tailwind": {"weight": 9, "target_level": 4, "importance": "core"},
                "Node.js & Express": {"weight": 11, "target_level": 3, "importance": "critical"},
                "REST & GraphQL APIs": {"weight": 9, "target_level": 4, "importance": "core"},
                "PostgreSQL": {"weight": 9, "target_level": 3, "importance": "core"},
                "Data Structures & Algorithms": {"weight": 10, "target_level": 3, "importance": "core"},
                "Git & GitHub": {"weight": 5, "target_level": 4, "importance": "core"},
                "Docker & Containers": {"weight": 5, "target_level": 2, "importance": "differentiator"},
                "Testing & QA": {"weight": 5, "target_level": 3, "importance": "differentiator"},
                "Security & Networking": {"weight": 5, "target_level": 2, "importance": "differentiator"},
            },
            "dsa_topics": [
                {"topic": "Arrays, Strings & Hash Maps", "priority": "High", "target_problems": 25},
                {"topic": "Async/Event Loop & Recursion", "priority": "High", "target_problems": 15},
                {"topic": "Trees & DOM Traversal (BFS/DFS)", "priority": "High", "target_problems": 18},
                {"topic": "Sliding Window & Sorting", "priority": "Medium", "target_problems": 15},
                {"topic": "Graphs & Topological Ordering", "priority": "Medium", "target_problems": 12},
            ],
            "system_design_topics": [
                "Real-Time Collaborative Editor / WebSockets Architecture",
                "Auth Session Flow (JWT vs HttpOnly Cookies, CSRF/XSS Defense)",
                "Full-Stack Pagination, Optimistic UI & Caching (React Query / Redis)",
                "File Upload Pipeline with Presigned URLs & CDN",
            ],
            "interview_questions": [
                {
                    "id": "fs-1",
                    "round": "Machine Coding",
                    "difficulty": "Medium",
                    "question": "Build a debounced search autocomplete component that prevents race conditions from out-of-order API responses.",
                    "hints": ["Use AbortController or request sequence IDs", "Handle loading, empty, and keyboard navigation states"],
                    "rubric": ["Debouncing implementation", "Race condition cancellation via AbortController", "Accessibility & keyboard handling"],
                },
                {
                    "id": "fs-2",
                    "round": "Backend & Security",
                    "difficulty": "Medium",
                    "question": "Compare storing JWTs in localStorage vs HttpOnly SameSite cookies. How do you mitigate CSRF and XSS?",
                    "hints": ["Explain token theft via XSS vs CSRF automatic cookie attachment"],
                    "rubric": ["Accurate threat model for XSS & CSRF", "SameSite=Lax/Strict behavior", "Refresh token rotation strategy"],
                },
                {
                    "id": "fs-3",
                    "round": "Database & APIs",
                    "difficulty": "Medium",
                    "question": "Why does offset pagination degrade on large tables, and how do you implement cursor-based pagination in SQL + REST?",
                    "hints": ["OFFSET scans and discards rows; keyset pagination uses indexed WHERE (created_at, id) < cursor"],
                    "rubric": ["Identifies O(N) offset scan bottleneck", "Composite tie-breaker cursor", "API response contract"],
                },
            ],
        },
        "ml_ai": {
            "id": "ml_ai",
            "title": "Machine Learning & AI Engineer",
            "tagline": "Train, fine-tune, evaluate, and deploy production ML models and LLM/RAG systems.",
            "interest_affinities": ["Generative AI & LLMs", "Machine Learning & Deep Learning", "Data Engineering & Analytics"],
            "required_skills": {
                "Python": {"weight": 15, "target_level": 4, "importance": "critical"},
                "Machine Learning": {"weight": 15, "target_level": 4, "importance": "critical"},
                "Deep Learning & PyTorch": {"weight": 14, "target_level": 3, "importance": "critical"},
                "LLMs & Generative AI": {"weight": 12, "target_level": 3, "importance": "core"},
                "Data Structures & Algorithms": {"weight": 11, "target_level": 3, "importance": "core"},
                "Statistics & Probability": {"weight": 9, "target_level": 3, "importance": "core"},
                "Data Analysis & Visualization": {"weight": 7, "target_level": 4, "importance": "core"},
                "SQL": {"weight": 6, "target_level": 3, "importance": "core"},
                "FastAPI / Django / Flask": {"weight": 6, "target_level": 3, "importance": "differentiator"},
                "Docker & Containers": {"weight": 5, "target_level": 3, "importance": "differentiator"},
            },
            "dsa_topics": [
                {"topic": "Arrays, Matrices & Sliding Window", "priority": "High", "target_problems": 20},
                {"topic": "Trees, Graphs & Search (Beam/BFS/DFS)", "priority": "High", "target_problems": 20},
                {"topic": "Dynamic Programming (Edit Distance / Sequences)", "priority": "Medium", "target_problems": 15},
                {"topic": "Heaps, Top-K & Priority Queues", "priority": "High", "target_problems": 15},
            ],
            "system_design_topics": [
                "Production RAG Pipeline (Chunking, Hybrid Retrieval, Reranking, Eval)",
                "Real-Time Recommendation & Ranking Engine (Candidate Gen -> Ranking)",
                "Model Serving Latency Optimization (Batching, Quantization, Caching)",
                "Feature Store & Data Drift Monitoring Architecture",
            ],
            "interview_questions": [
                {
                    "id": "ml-1",
                    "round": "ML Theory",
                    "difficulty": "Medium",
                    "question": "Your binary classifier achieves 99% accuracy on fraud detection, yet the business says it misses most fraud. Diagnose and fix it.",
                    "hints": ["Class imbalance traps accuracy", "Discuss Precision-Recall AUC, F1, cost-sensitive thresholds, SMOTE/class weights"],
                    "rubric": ["Identifies class imbalance flaw", "Chooses PR-AUC / recall@precision", "Proposes threshold tuning & resampling"],
                },
                {
                    "id": "ml-2",
                    "round": "AI System Design",
                    "difficulty": "Hard",
                    "question": "Design a low-hallucination RAG assistant over 500k internal technical docs with strict access permissions.",
                    "hints": ["Pre-filtering ACLs in vector DB, hybrid BM25 + dense embeddings, reranker, grounded citation evals"],
                    "rubric": ["Chunking & hybrid search", "Document-level ACL security", "Offline/online RAGAS evaluation metrics"],
                },
                {
                    "id": "ml-3",
                    "round": "Deep Learning Coding",
                    "difficulty": "Medium",
                    "question": "Explain scaled dot-product attention and why we divide by sqrt(d_k). Implement attention forward pass conceptually.",
                    "hints": ["Prevent softmax saturation when dot product variance grows with d_k"],
                    "rubric": ["Correct QK^T / sqrt(d_k) formula", "Variance scaling explanation", "Masking & softmax numerical stability"],
                },
            ],
        },
        "data_scientist": {
            "id": "data_scientist",
            "title": "Data Scientist",
            "tagline": "Turn messy datasets into causal insights, predictive models, and product experiments.",
            "interest_affinities": ["Data Engineering & Analytics", "Machine Learning & Deep Learning", "Product Strategy & Growth", "FinTech & Payments"],
            "required_skills": {
                "Python": {"weight": 14, "target_level": 4, "importance": "critical"},
                "SQL": {"weight": 16, "target_level": 4, "importance": "critical"},
                "Statistics & Probability": {"weight": 16, "target_level": 4, "importance": "critical"},
                "Machine Learning": {"weight": 14, "target_level": 3, "importance": "critical"},
                "Data Analysis & Visualization": {"weight": 14, "target_level": 4, "importance": "core"},
                "Product Thinking & Metrics": {"weight": 10, "target_level": 3, "importance": "core"},
                "Data Structures & Algorithms": {"weight": 6, "target_level": 2, "importance": "differentiator"},
                "ETL & Big Data (Spark/Airflow)": {"weight": 5, "target_level": 2, "importance": "differentiator"},
                "Communication & Leadership": {"weight": 5, "target_level": 4, "importance": "core"},
            },
            "dsa_topics": [
                {"topic": "SQL Window Functions, CTEs & Cohort Queries", "priority": "High", "target_problems": 30},
                {"topic": "Python Arrays, Dicts & Simulation", "priority": "High", "target_problems": 20},
                {"topic": "Probability & Sampling Coding Problems", "priority": "Medium", "target_problems": 15},
            ],
            "system_design_topics": [
                "End-to-End A/B Experimentation Platform & Guardrail Metrics",
                "Customer Churn Prediction & Uplift Modeling Pipeline",
                "North-Star Metric Tree & Funnel Diagnostics",
            ],
            "interview_questions": [
                {
                    "id": "ds-1",
                    "round": "Experimentation & Stats",
                    "difficulty": "Medium",
                    "question": "An A/B test shows +4% conversion (p=0.03) after 3 days, but the PM wants to ship early. What do you check before deciding?",
                    "hints": ["Peeking/multiple testing problem, novelty effect, sample ratio mismatch (SRM), weekday bias"],
                    "rubric": ["Catches peeking bias", "Checks SRM & power calculation", "Evaluates guardrail metrics"],
                },
                {
                    "id": "ds-2",
                    "round": "SQL & Analytics",
                    "difficulty": "Medium",
                    "question": "Write a SQL approach to compute 7-day rolling active users and month-over-month retention cohorts.",
                    "hints": ["Use self-joins or range window frames and DATE_TRUNC cohort grouping"],
                    "rubric": ["Proper cohort definition", "Window function / join accuracy", "Edge cases (duplicate daily events)"],
                },
            ],
        },
        "data_engineer": {
            "id": "data_engineer",
            "title": "Data Engineer",
            "tagline": "Architect reliable data pipelines, lakehouses, streaming ingestion, and analytics infrastructure.",
            "interest_affinities": ["Data Engineering & Analytics", "Distributed Systems", "Cloud Infrastructure & DevOps"],
            "required_skills": {
                "SQL": {"weight": 16, "target_level": 4, "importance": "critical"},
                "Python": {"weight": 14, "target_level": 4, "importance": "critical"},
                "ETL & Big Data (Spark/Airflow)": {"weight": 16, "target_level": 3, "importance": "critical"},
                "PostgreSQL": {"weight": 10, "target_level": 4, "importance": "core"},
                "Cloud Platforms (AWS/GCP/Azure)": {"weight": 11, "target_level": 3, "importance": "core"},
                "Data Structures & Algorithms": {"weight": 10, "target_level": 3, "importance": "core"},
                "System Design": {"weight": 9, "target_level": 3, "importance": "core"},
                "Docker & Containers": {"weight": 7, "target_level": 3, "importance": "differentiator"},
                "CI/CD & Linux": {"weight": 7, "target_level": 3, "importance": "differentiator"},
            },
            "dsa_topics": [
                {"topic": "Complex SQL Joins, Windows & Optimization", "priority": "High", "target_problems": 30},
                {"topic": "Arrays, Hash Maps & Streaming Algorithms", "priority": "High", "target_problems": 20},
                {"topic": "Graphs / DAG Scheduling (Topological Sort)", "priority": "Medium", "target_problems": 15},
            ],
            "system_design_topics": [
                "Lambda vs Kappa Streaming Pipeline (Kafka + Spark + Iceberg)",
                "Idempotent Backfills & Slowly Changing Dimensions (SCD Type 2)",
                "Data Quality Contracts & Partitioning in Parquet/Delta Lake",
            ],
            "interview_questions": [
                {
                    "id": "de-1",
                    "round": "Data Architecture",
                    "difficulty": "Medium",
                    "question": "How do you guarantee idempotency and handle late-arriving events in a daily Spark + Airflow ETL pipeline?",
                    "hints": ["Partition overwrites (merge/upsert), watermarks, deterministic partition keys"],
                    "rubric": ["Idempotent write pattern", "Late-data watermarking / lookback window", "Backfill safety"],
                },
                {
                    "id": "de-2",
                    "round": "Distributed Processing",
                    "difficulty": "Medium",
                    "question": "A Spark join job is failing due to severe data skew on a single customer_id. How do you resolve it?",
                    "hints": ["Broadcast hash join for small tables, key salting, Adaptive Query Execution (AQE)"],
                    "rubric": ["Diagnoses skew impact on tasks", "Salting or broadcast join solution", "AQE awareness"],
                },
            ],
        },
        "devops": {
            "id": "devops",
            "title": "Cloud & DevOps / SRE Engineer",
            "tagline": "Automate cloud infrastructure, CI/CD, containers, observability, and zero-downtime deployments.",
            "interest_affinities": ["Cloud Infrastructure & DevOps", "Distributed Systems", "Cybersecurity & AppSec", "Open Source & Developer Tools"],
            "required_skills": {
                "CI/CD & Linux": {"weight": 16, "target_level": 4, "importance": "critical"},
                "Docker & Containers": {"weight": 14, "target_level": 4, "importance": "critical"},
                "Cloud Platforms (AWS/GCP/Azure)": {"weight": 15, "target_level": 4, "importance": "critical"},
                "Kubernetes": {"weight": 13, "target_level": 3, "importance": "critical"},
                "Operating Systems & Networks": {"weight": 11, "target_level": 4, "importance": "core"},
                "Python": {"weight": 9, "target_level": 3, "importance": "core"},
                "Git & GitHub": {"weight": 6, "target_level": 4, "importance": "core"},
                "Security & Networking": {"weight": 8, "target_level": 3, "importance": "core"},
                "System Design": {"weight": 8, "target_level": 3, "importance": "differentiator"},
            },
            "dsa_topics": [
                {"topic": "Scripting, Log Parsing & Hash Maps", "priority": "High", "target_problems": 20},
                {"topic": "Graphs, Networks & Dependency Resolution", "priority": "Medium", "target_problems": 15},
                {"topic": "Concurrency & Rate Limiting", "priority": "Medium", "target_problems": 12},
            ],
            "system_design_topics": [
                "Zero-Downtime Blue/Green & Canary Deployment Pipeline",
                "Multi-Region High Availability & Disaster Recovery (RTO/RPO)",
                "Observability Stack (Metrics, Logs, Traces, SLO Error Budgets)",
            ],
            "interview_questions": [
                {
                    "id": "ops-1",
                    "round": "Troubleshooting & Linux",
                    "difficulty": "Medium",
                    "question": "A production Kubernetes pod enters CrashLoopBackOff right after a release. Walk through your debugging steps.",
                    "hints": ["kubectl describe pod, logs --previous, OOMKilled vs livenessProbe failure, config/secret mount"],
                    "rubric": ["Systematic kubectl inspection", "Distinguishes OOMKilled vs app panic vs probe", "Rollback & postmortem"],
                },
                {
                    "id": "ops-2",
                    "round": "Cloud Architecture",
                    "difficulty": "Medium",
                    "question": "How do you design a CI/CD pipeline with Terraform and GitHub Actions that prevents accidental production deletion?",
                    "hints": ["Plan on PR, state locking, OIDC keyless auth, least-privilege IAM, manual approval gates"],
                    "rubric": ["Remote state locking", "OIDC security vs static secrets", "Plan-review-apply separation"],
                },
            ],
        },
        "frontend": {
            "id": "frontend",
            "title": "Frontend & UI Engineer",
            "tagline": "Craft accessible, high-performance, interactive web applications and design systems.",
            "interest_affinities": ["Frontend & Design Systems", "Full-Stack Product Engineering", "Mobile Engineering"],
            "required_skills": {
                "JavaScript": {"weight": 16, "target_level": 4, "importance": "critical"},
                "TypeScript": {"weight": 14, "target_level": 4, "importance": "critical"},
                "React": {"weight": 16, "target_level": 4, "importance": "critical"},
                "HTML & CSS / Tailwind": {"weight": 14, "target_level": 4, "importance": "critical"},
                "REST & GraphQL APIs": {"weight": 8, "target_level": 3, "importance": "core"},
                "Testing & QA": {"weight": 8, "target_level": 3, "importance": "core"},
                "Data Structures & Algorithms": {"weight": 10, "target_level": 3, "importance": "core"},
                "Git & GitHub": {"weight": 6, "target_level": 4, "importance": "core"},
                "Security & Networking": {"weight": 4, "target_level": 2, "importance": "differentiator"},
                "Product Thinking & Metrics": {"weight": 4, "target_level": 3, "importance": "differentiator"},
            },
            "dsa_topics": [
                {"topic": "DOM Trees, Recursion & Deep Clone/Diff", "priority": "High", "target_problems": 20},
                {"topic": "Arrays, Strings & Event Scheduling", "priority": "High", "target_problems": 20},
                {"topic": "Closures, Promises & Async Concurrency Pool", "priority": "High", "target_problems": 15},
            ],
            "system_design_topics": [
                "Core Web Vitals Optimization (LCP, INP, CLS)",
                "Design System Component API & Accessibility (WCAG/ARIA)",
                "Virtual Scrolling for 100k-Row Data Grids",
            ],
            "interview_questions": [
                {
                    "id": "fe-1",
                    "round": "JS Internals & Async",
                    "difficulty": "Medium",
                    "question": "Implement a Promise.allSettled polyfill and explain microtask vs macrotask scheduling in the browser event loop.",
                    "hints": ["Track completion count, resolve with {status, value/reason} preserving input order"],
                    "rubric": ["Order preservation", "Handles non-promise primitives", "Accurate microtask queue explanation"],
                },
                {
                    "id": "fe-2",
                    "round": "Frontend System Design",
                    "difficulty": "Medium",
                    "question": "A dashboard page has an LCP of 4.2s and sluggish scrolling. How do you profile and optimize it?",
                    "hints": ["Code splitting, preload hero assets, memoization/virtualization, avoid layout thrashing"],
                    "rubric": ["DevTools Performance/Network profiling", "Concrete LCP fixes", "Virtualization & paint optimization"],
                },
            ],
        },
        "cybersecurity": {
            "id": "cybersecurity",
            "title": "Cybersecurity / AppSec Engineer",
            "tagline": "Secure applications, cloud environments, networks, and identity layers against real threats.",
            "interest_affinities": ["Cybersecurity & AppSec", "Cloud Infrastructure & DevOps", "Operating Systems & Networks"],
            "required_skills": {
                "Security & Networking": {"weight": 20, "target_level": 4, "importance": "critical"},
                "Operating Systems & Networks": {"weight": 16, "target_level": 4, "importance": "critical"},
                "CI/CD & Linux": {"weight": 12, "target_level": 4, "importance": "critical"},
                "Python": {"weight": 12, "target_level": 3, "importance": "core"},
                "Cloud Platforms (AWS/GCP/Azure)": {"weight": 10, "target_level": 3, "importance": "core"},
                "REST & GraphQL APIs": {"weight": 8, "target_level": 3, "importance": "core"},
                "Docker & Containers": {"weight": 7, "target_level": 3, "importance": "differentiator"},
                "SQL": {"weight": 7, "target_level": 3, "importance": "core"},
                "Data Structures & Algorithms": {"weight": 8, "target_level": 2, "importance": "differentiator"},
            },
            "dsa_topics": [
                {"topic": "Strings, Parsing & Regex Safety", "priority": "High", "target_problems": 15},
                {"topic": "Graphs (Attack Paths & Network Topology)", "priority": "Medium", "target_problems": 15},
                {"topic": "Bit Manipulation & Cryptography Basics", "priority": "Medium", "target_problems": 12},
            ],
            "system_design_topics": [
                "Zero-Trust IAM & OAuth2/OIDC Architecture",
                "Secure CI/CD Supply Chain (SBOM, SAST/DAST, Secret Scanning)",
                "Threat Modeling a Multi-Tenant SaaS API (STRIDE)",
            ],
            "interview_questions": [
                {
                    "id": "sec-1",
                    "round": "AppSec Deep Dive",
                    "difficulty": "Medium",
                    "question": "Explain SSRF (Server-Side Request Forgery) in cloud apps and how to defend against metadata service theft.",
                    "hints": ["IMDSv2 session tokens, strict URL allowlists, DNS rebinding protection, egress firewall"],
                    "rubric": ["Accurate SSRF exploit path", "IMDSv2 mitigation", "Defense-in-depth validation"],
                },
                {
                    "id": "sec-2",
                    "round": "Network & Auth",
                    "difficulty": "Medium",
                    "question": "Walk through a TLS 1.3 handshake and why Forward Secrecy matters.",
                    "hints": ["1-RTT ephemeral ECDHE key exchange, server cert verification, compromise of long-term key doesn't decrypt past traffic"],
                    "rubric": ["TLS 1.3 1-RTT flow", "Ephemeral key exchange", "Forward secrecy guarantee"],
                },
            ],
        },
        "pm_tech": {
            "id": "pm_tech",
            "title": "Associate Product Manager (Tech)",
            "tagline": "Define product strategy, prioritize high-leverage features, and align engineering with user outcomes.",
            "interest_affinities": ["Product Strategy & Growth", "Generative AI & LLMs", "Full-Stack Product Engineering", "FinTech & Payments"],
            "required_skills": {
                "Product Thinking & Metrics": {"weight": 22, "target_level": 4, "importance": "critical"},
                "Communication & Leadership": {"weight": 16, "target_level": 4, "importance": "critical"},
                "Data Analysis & Visualization": {"weight": 14, "target_level": 3, "importance": "core"},
                "SQL": {"weight": 12, "target_level": 3, "importance": "core"},
                "Statistics & Probability": {"weight": 10, "target_level": 3, "importance": "core"},
                "System Design": {"weight": 10, "target_level": 2, "importance": "core"},
                "REST & GraphQL APIs": {"weight": 8, "target_level": 2, "importance": "differentiator"},
                "LLMs & Generative AI": {"weight": 8, "target_level": 2, "importance": "differentiator"},
            },
            "dsa_topics": [
                {"topic": "SQL Funnel & Retention Queries", "priority": "High", "target_problems": 20},
                {"topic": "Product Estimation & Fermi Sizing", "priority": "High", "target_problems": 15},
            ],
            "system_design_topics": [
                "API Tradeoffs, Latency Budgets & Tech Debt Prioritization",
                "Experimentation Guardrails & Rollout Plans",
                "AI Feature Feasibility, Cost-per-Query & Latency UX",
            ],
            "interview_questions": [
                {
                    "id": "pm-1",
                    "round": "Product Sense",
                    "difficulty": "Medium",
                    "question": "Design a placement readiness feature inside a campus career app. What is your North Star metric and MVP?",
                    "hints": ["Define user segments, pain points, prioritized MVP scope, and measurable outcome metrics"],
                    "rubric": ["Clear user segmentation", "RICE/impact prioritization", "North Star + guardrail metrics"],
                },
                {
                    "id": "pm-2",
                    "round": "Root Cause Analysis",
                    "difficulty": "Medium",
                    "question": "Daily active users dropped 15% week-over-week on your student portal. Structure your investigation.",
                    "hints": ["Check telemetry/logging first, segment by OS/geography/funnel step, internal releases vs external events"],
                    "rubric": ["Verifies data integrity first", "Systematic internal vs external breakdown", "Actionable next steps"],
                },
            ],
        },
    }


SAMPLE_PERSONAS = [
        {
            "id": "persona-backend-ai",
            "label": "Aarav Sharma — Final-Year CS (Backend & AI Aspirant)",
            "name": "Aarav Sharma",
            "degree": "B.Tech Computer Science, 2027 (CGPA: 8.6/10)",
            "target_role": "sde",
            "company_tier": "faang",
            "timeline_weeks": 12,
            "weekly_hours": 18,
            "interests": ["Distributed Systems", "Generative AI & LLMs", "Open Source & Developer Tools"],
            "career_goal": "Land an SDE-1 / Backend Engineering placement at a top product company by mastering distributed systems, DSA, and production backend projects.",
            "resume_text": """Aarav Sharma
    B.Tech in Computer Science & Engineering | Graduating May 2027 | CGPA: 8.6/10
    Email: aarav.sharma@example.edu | GitHub: github.com/aarav-dev

    EDUCATION
    XYZ Institute of Technology — B.Tech Computer Science (2023 - 2027)
    Coursework: Data Structures, Algorithms, Operating Systems, DBMS, Computer Networks

    EXPERIENCE
    Software Engineering Intern, FinFlow Labs (May 2026 - Jul 2026)
    - Built REST APIs using Python and FastAPI for transaction reconciliation, reducing manual ops review time by 35%.
    - Designed PostgreSQL schemas and optimized slow reporting queries by 42% using composite indexing.
    - Collaborated with 4 engineers using Git, GitHub Actions, and Pytest unit tests.

    PROJECTS
    1. DocuMind RAG Assistant | Python, FastAPI, LangChain, PostgreSQL, Docker
    - Built a semantic document Q&A engine serving 200+ campus users with sub-900ms median response latency.
    - Containerized backend services using Docker for reproducible local deployment.

    2. Real-Time Code Collab Board | React, Node.js, WebSockets, JavaScript
    - Implemented multi-user room synchronization and basic syntax highlighting.

    SKILLS
    Languages: Python, C++, JavaScript, SQL
    Frameworks & Tools: FastAPI, React, Node.js, Git, Docker, Pytest
    Databases: PostgreSQL, MongoDB
    CS Core: Data Structures & Algorithms, OOP, Operating Systems
    """,
        },
        {
            "id": "persona-ml-ds",
            "label": "Meera Nair — 3rd-Year Data & ML Student",
            "name": "Meera Nair",
            "degree": "B.E. Artificial Intelligence & Data Science, 2027 (CGPA: 9.1/10)",
            "target_role": "ml_ai",
            "company_tier": "startup",
            "timeline_weeks": 10,
            "weekly_hours": 15,
            "interests": ["Generative AI & LLMs", "Machine Learning & Deep Learning", "Data Engineering & Analytics"],
            "career_goal": "Secure an ML Engineer internship or placement building production LLM and applied machine learning pipelines.",
            "resume_text": """Meera Nair
    B.E. Artificial Intelligence & Data Science | 2027 | CGPA: 9.1/10

    SUMMARY
    AI/ML undergraduate passionate about NLP, deep learning, and deploying practical data products.

    EXPERIENCE
    Data Science Intern, RetailPulse Analytics (Jun 2026 - Aug 2026)
    - Trained XGBoost demand forecasting models on 1.2M SKU rows, improving MAPE by 14%.
    - Automated weekly EDA dashboards with Python, Pandas, Matplotlib, and SQL.

    PROJECTS
    1. MedSummarizer LLM | Python, PyTorch, Hugging Face, Streamlit
    - Fine-tuned a DistilBERT clinical note classifier achieving 91% F1-score.
    2. Customer Churn Predictor | Scikit-learn, Pandas, SQL
    - Built end-to-end feature pipeline and interactive risk scoring notebook.

    SKILLS
    Python, SQL, Machine Learning, Scikit-learn, PyTorch, Pandas, NumPy, Statistics, Git
    """,
        },
        {
            "id": "persona-fullstack",
            "label": "Rohan Verma — Full-Stack Product Builder",
            "name": "Rohan Verma",
            "degree": "B.Tech Information Technology, 2027 (CGPA: 8.1/10)",
            "target_role": "fullstack",
            "company_tier": "startup",
            "timeline_weeks": 8,
            "weekly_hours": 20,
            "interests": ["Full-Stack Product Engineering", "Frontend & Design Systems", "FinTech & Payments"],
            "career_goal": "Join a high-growth product startup as a Full-Stack Engineer shipping fast, polished React + Node/TypeScript applications.",
            "resume_text": """Rohan Verma
    B.Tech Information Technology | Graduating 2027 | CGPA: 8.1/10

    PROJECTS
    1. CampusBazaar Marketplace | React, TypeScript, Tailwind CSS, Node.js, Express, MongoDB
    - Shipped student peer-to-peer marketplace with 450+ active listings and JWT authentication.
    - Improved mobile Lighthouse score from 64 to 94 by lazy-loading images and splitting routes.

    2. SplitWise Clone API | Node.js, Express, PostgreSQL, REST API
    - Implemented group expense splitting logic and automated integration checks.

    HACKATHONS & LEADERSHIP
    - Winner, Smart Campus Hackathon 2026 (built accessible React dashboard in 36 hours across a 4-person team).

    SKILLS
    JavaScript, TypeScript, React, HTML5, CSS3, Tailwind, Node.js, Express, MongoDB, PostgreSQL, Git
    """,
        },
    ]