# 🕵️ LLM BOND: THE DETECTIVE - Architecture Plan

## Kharagpur Data Science Hackathon 2026

---

## 🎯 Problem Summary

**Task:** Given a complete novel (100k+ words) and a hypothetical backstory for a character, determine if the backstory is **consistent** or **contradicts** the narrative.

**Output:** Binary classification (`1` = Consistent, `0` = Contradict) + Evidence Rationale

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           LLM BOND: THE DETECTIVE                           │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────────────────────┐  │
│  │   NOVEL      │    │  BACKSTORY   │    │     PATHWAY FRAMEWORK        │  │
│  │   (.txt)     │───▶│   (JSON)     │───▶│  - Document Ingestion        │  │
│  │   100k+ words│    │   Claims     │    │  - Vector Store              │  │
│  └──────────────┘    └──────────────┘    │  - Retrieval Pipeline        │  │
│                                          └──────────────────────────────┘  │
│                                                      │                      │
│                                                      ▼                      │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                    EVIDENCE EXTRACTION LAYER                         │  │
│  │  ┌────────────────┐  ┌────────────────┐  ┌────────────────────────┐ │  │
│  │  │ Semantic       │  │ Constraint     │  │ Multi-hop              │ │  │
│  │  │ Chunking       │  │ Extraction     │  │ Retrieval              │ │  │
│  │  └────────────────┘  └────────────────┘  └────────────────────────┘ │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
│                                                      │                      │
│                                                      ▼                      │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                    REASONING ENGINE                                  │  │
│  │  ┌────────────────┐  ┌────────────────┐  ┌────────────────────────┐ │  │
│  │  │ Backstory      │  │ Claim-Evidence │  │ Causal                 │ │  │
│  │  │ Parser         │  │ Matcher        │  │ Consistency Checker    │ │  │
│  │  └────────────────┘  └────────────────┘  └────────────────────────┘ │  │
│  │                                                                      │  │
│  │  ┌────────────────┐  ┌────────────────┐  ┌────────────────────────┐ │  │
│  │  │ Temporal       │  │ Character      │  │ LLM Reasoning          │ │  │
│  │  │ Analyzer       │  │ State Tracker  │  │ Agent                  │ │  │
│  │  └────────────────┘  └────────────────┘  └────────────────────────┘ │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
│                                                      │                      │
│                                                      ▼                      │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                    CLASSIFICATION & OUTPUT                           │  │
│  │  ┌────────────────┐  ┌────────────────┐  ┌────────────────────────┐ │  │
│  │  │ Evidence       │  │ Confidence     │  │ Binary                 │ │  │
│  │  │ Aggregator     │  │ Scorer         │  │ Classifier             │ │  │
│  │  └────────────────┘  └────────────────┘  └────────────────────────┘ │  │
│  │                              │                                       │  │
│  │                              ▼                                       │  │
│  │                    ┌────────────────────┐                           │  │
│  │                    │ Evidence Rationale │                           │  │
│  │                    │ Generator          │                           │  │
│  │                    └────────────────────┘                           │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
│                                                      │                      │
│                                                      ▼                      │
│                              OUTPUT: {prediction: 0|1, rationale: "..."}    │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
LLM BOND- THE DETECTIVE/
├── src/
│   ├── __init__.py
│   ├── config.py                 # Configuration settings
│   ├── main.py                   # Entry point
│   │
│   ├── data/
│   │   ├── __init__.py
│   │   ├── loader.py             # Data loading utilities
│   │   ├── preprocessor.py       # Text preprocessing
│   │   └── chunker.py            # Semantic chunking strategies
│   │
│   ├── pathway_integration/
│   │   ├── __init__.py
│   │   ├── document_store.py     # Pathway document management
│   │   ├── vector_store.py       # Pathway vector store setup
│   │   └── retriever.py          # Pathway-based retrieval
│   │
│   ├── reasoning/
│   │   ├── __init__.py
│   │   ├── backstory_parser.py   # Extract structured claims
│   │   ├── constraint_tracker.py # Track narrative constraints
│   │   ├── causal_analyzer.py    # Causal reasoning logic
│   │   └── evidence_matcher.py   # Match claims to evidence
│   │
│   ├── llm/
│   │   ├── __init__.py
│   │   ├── client.py             # LLM API client
│   │   ├── prompts.py            # Prompt templates
│   │   └── agent.py              # Reasoning agent
│   │
│   ├── classification/
│   │   ├── __init__.py
│   │   ├── aggregator.py         # Evidence aggregation
│   │   ├── classifier.py         # Final binary classification
│   │   └── rationale_gen.py      # Generate evidence rationale
│   │
│   └── utils/
│       ├── __init__.py
│       └── helpers.py            # Utility functions
│
├── data/
│   ├── novels/                   # Input novels (.txt)
│   ├── backstories/              # Hypothetical backstories
│   └── outputs/                  # Generated outputs
│
├── tests/
│   ├── __init__.py
│   └── test_pipeline.py
│
├── notebooks/
│   └── exploration.ipynb
│
├── results.csv                   # Final submission results
├── requirements.txt
├── README.md
├── ARCHITECTURE_PLAN.md
└── report/
    └── report.pdf                # 10-page report
```

---

## 🔧 Key Components

### 1. **Pathway Integration Layer**
- **Document Ingestion:** Load novels and backstories
- **Vector Store:** Index text chunks with embeddings
- **Retrieval:** Semantic search for relevant passages

### 2. **Semantic Chunking Strategy**
```python
# Chunking approaches:
1. Chapter-aware splitting     # Respects narrative structure
2. Overlapping windows         # Maintains context continuity  
3. Semantic similarity bounds  # Groups related content
4. Character-centric chunks    # Tracks character arcs
```

### 3. **Backstory Parser**
Extract structured claims:
- **Events:** What happened to the character
- **Beliefs:** What the character believes
- **Motivations:** Why they act certain ways
- **Temporal markers:** When things occurred
- **Relationships:** Connections to other characters

### 4. **Constraint Tracking System**
Track narrative "rules" established in the novel:
- Character traits and their evolution
- Established facts and world rules
- Causal chains and dependencies
- Temporal sequences

### 5. **Causal Reasoning Engine**
For each backstory claim:
1. Retrieve relevant novel passages
2. Check if claim is compatible with established facts
3. Verify causal plausibility (backstory → novel events)
4. Detect implicit contradictions

### 6. **Evidence Aggregation**
- Combine individual claim assessments
- Weight by confidence and relevance
- Handle conflicting signals
- Produce final binary decision

---

## 📊 Evaluation Criteria

| Dimension | What We'll Demonstrate |
|-----------|----------------------|
| **Accuracy** | High precision on consistency detection |
| **Robustness** | Handle edge cases, ambiguous backstories |
| **Long Context** | Effective chunking + retrieval over 100k+ words |
| **Causal Reasoning** | Distinguish correlation from causation |
| **Evidence Quality** | Clear linkage between claims and text |

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| **Framework** | Pathway (required) |
| **Vector Store** | Pathway Vector Store |
| **Embeddings** | OpenAI / Sentence-Transformers |
| **LLM** | GPT-4 / Claude for reasoning |
| **Language** | Python 3.10+ |
| **Chunking** | LangChain / Custom |

---

## 📝 Development Phases

### Phase 1: Foundation (Days 1-2)
- [ ] Project structure setup
- [ ] Pathway integration
- [ ] Data loading pipeline

### Phase 2: Core Pipeline (Days 3-5)
- [ ] Chunking strategy
- [ ] Vector store indexing
- [ ] Retrieval system

### Phase 3: Reasoning (Days 6-8)
- [ ] Backstory parser
- [ ] Constraint tracker
- [ ] Causal analyzer

### Phase 4: Classification (Days 9-10)
- [ ] Evidence aggregation
- [ ] Binary classifier
- [ ] Rationale generator

### Phase 5: Testing & Polish (Days 11-12)
- [ ] Evaluation on test set
- [ ] Report writing
- [ ] Final packaging

---

## 🎯 Success Metrics

1. **Classification Accuracy:** > 85% on test set
2. **Reasoning Quality:** Clear, evidence-backed rationales
3. **Long Context Handling:** No information loss over 100k+ words
4. **Reproducibility:** Clean, runnable code
5. **Report Clarity:** Well-documented approach

---

*Let's build the detective that solves narrative mysteries!* 🕵️
