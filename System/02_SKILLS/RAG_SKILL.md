# RAG (Retrieval-Augmented Generation) Skill

## Metadata

| Field    | Value       |
| -------- | ----------- |
| Name     | rag         |
| Version  | 1.0.0       |
| Category | Engineering |
| Tier     | Active      |

## Purpose

Enable OpenAgentOS to build retrieval-augmented generation systems that ground AI answers in trusted external documents, reducing hallucinations and providing highly contextual, source-backed information.

## Scope Boundaries

### When To Use

- Building systems that answer queries based on custom document vaults, personal notes, or API docs.
- Optimizing text parsing, chunking strategies, embedding generation, and vector indexing.
- Designing retrieval systems (semantic vector search, keyword search, hybrid search, rerankers).
- Grounding LLM responses and generating traceable source citations.

### When NOT To Use

- Building standard structured data pipelines or transactional databases → use [Data Engineering Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/DATA_ENGINEERING_SKILL.md).
- Implementing frontend components or styling app pages → use [Feature Implementation Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/FEATURE_IMPLEMENTATION_SKILL.md).
- Fine-tuning foundation LLMs or hosting local model API endpoints → out of scope.

## Inputs

- User search queries or chat statements
- Raw knowledge documents (PDFs, Markdown notes, text, JSON)
- Indexing requirements (model embeddings, chunk size, overlap)
- Target retrieval database (e.g., Chroma, Qdrant, PGVector)

## Outputs

- Document parse schemas, chunk files, and vector indices
- Custom prompt templates optimized for RAG retrieval
- Grounded AI response systems generating citations
- Evaluation stats on chunk similarity and model answer quality

## Workflow

1. Define the RAG objective, search domains, and performance expectations.
2. Select, extract, and clean raw source documents.
3. Determine chunking strategy (character-limit, semantic, recursive) and overlap values.
4. Generate embeddings using target models and store them in a vector index.
5. Implement retrieval logic matching semantic distance and keyword queries.
6. Design prompt templates that pass retrieved contexts to the generation LLM.
7. Instruct the generator model to cite sources and admit lack of information when context is absent.
8. Evaluate the RAG pipeline using ground-truth question sets (measuring retrieval recall and generation faithfulness).

## Checklist

- [ ] Chunking sizes are optimized (neither too broad nor lacking context).
- [ ] Retrieval queries accurately yield relevant text chunks.
- [ ] Generated answers cite specific source documents or links.
- [ ] The system does not hallucinate when context is missing.
- [ ] Evaluation loop validates retrieval accuracy and generation quality.

## Examples

- Build an Obsidian-vault search assistant that retrieves career plans to answer goals-related prompts.
- Implement a hybrid semantic-keyword search pipeline over research PDF papers.
- Set up a dbt documentation assistant utilizing metadata summaries.

## Best Practices

- Always clean raw text (removing boilerplates, headers) before generating embeddings.
- Prefer recursive character chunking to keep sentences intact.
- If context is insufficient to answer the query, instruct the model to say "I don't know" rather than fabricating details.
- Continually validate retrieval quality before tuning generator prompts.
