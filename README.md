# Vault Agent

> An AI-powered personal knowledge vault agent that organizes, connects, and evolves your knowledge.

## Overview

Vault Agent is a personal AI knowledge management system designed to transform raw documents into structured, connected, and evolving knowledge.

It is not just a note-taking tool or a RAG chatbot.
It acts as an intelligent agent that continuously processes, organizes, and understands your knowledge base.

## Core Idea

> Knowledge should not be stored. It should be structured, connected, and continuously evolving.

Vault Agent focuses on three key capabilities:

- **Understanding**: extract summaries, tags, and concepts
- **Connecting**: link related documents and ideas
- **Evolving**: build long-term knowledge and user memory

## System Architecture

The system is designed as a modular AI application with clear separation between UI, API, and knowledge processing layers.

```text
Frontend (Nuxt 4)
  |-- Chat Interface
  |-- Document Management
  `-- Knowledge View

Backend (FastAPI)
  |-- API Layer
  |-- Service Layer
  `-- Workflow Layer

Knowledge Processing
  |-- Ingestion (parse / chunk)
  |-- Retrieval (vector search)
  |-- Structuring (summary / tags)
  `-- Linking (relationships)

Storage
  |-- PostgreSQL (metadata & memory)
  |-- Chroma (vector embeddings)
  `-- File Storage (raw documents)

LLM Layer
  |-- Answer Generation
  |-- Knowledge Extraction
  `-- Memory Update
```

## Key Modules

### Ingestion

- Document parsing (Markdown / PDF)
- Chunking and preprocessing
- Metadata extraction

### Retrieval

- Embedding-based semantic search
- Context assembly for LLM
- Source-aware retrieval

### Knowledge Structuring

- Automatic summarization
- Tag generation
- Concept extraction

### Knowledge Linking

- Similarity-based document linking
- Topic clustering
- Related knowledge suggestion

### Agent Workflow

- Query understanding
- Retrieval and reasoning
- Response generation
- Memory update

### Memory System

- User interest tracking
- Frequent topic detection
- Long-term knowledge evolution

## Tech Stack

### Frontend

- Nuxt 4 (Vue 3 + TypeScript)
- Pinia
- Tailwind CSS

### Backend

- FastAPI
- SQLAlchemy
- Alembic

### AI / Data

- Chroma (vector database)
- LLM APIs (OpenAI / Claude / local models)

### Storage

- PostgreSQL
- Local file storage

## Current Focus

This project is currently focused on building the foundation:

- Document ingestion pipeline
- RAG-based question answering
- Knowledge structuring (summary, tags)
- Basic knowledge linking

## Future Directions

- Memory-aware agent behavior
- Daily knowledge digest
- Knowledge graph visualization
- Multi-document reasoning
- Personalized learning guidance

## Vision

Vault Agent aims to become a personal knowledge operating system.

It is not just storing information.
It helps you understand, connect, and grow your knowledge over time.
