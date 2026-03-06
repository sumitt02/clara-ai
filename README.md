# Clara AI Automation Pipeline Assignment

## Overview

This project implements a **zero cost automation pipeline** that converts demo call transcripts into a **Retell Agent draft configuration**, and updates that configuration after onboarding calls.

The system processes transcripts, extracts structured business information, generates an agent configuration, and tracks version changes with a changelog.

The workflow is automated using **Python scripts and an API server**, and outputs are stored in structured JSON files.

---

# Architecture

The system contains two pipelines.

### Pipeline A: Demo Call → Preliminary Agent

Transcript → Extraction → Account Memo → Agent Spec → Storage

Steps:

1. Read transcript
2. Extract structured business data
3. Generate agent configuration
4. Store outputs as version **v1**

---

### Pipeline B: Onboarding Call → Agent Update

Onboarding transcript → Extract updates → Update memo → Generate new agent → Changelog

Steps:

1. Process onboarding transcript
2. Update existing account memo
3. Generate updated agent configuration
4. Store outputs as version **v2**
5. Create changelog

---

# Project Structure

```
clara-ai-assignment/

dataset/
  transcripts/           # demo and onboarding transcripts

scripts/
  transcribe_audio.py    # audio transcription (optional)
  llm_extract.py         # transcript → structured memo
  generate_agent.py      # memo → agent spec
  update_agent.py        # onboarding update → v2 agent
  create_changelog.py    # v1 vs v2 diff generator

outputs/
  accounts/
    acc_001/
      v1/
        account_memo.json
        agent_spec.json
      v2/
        account_memo.json
        agent_spec.json

changelog/
  acc_001_changes.md

api_server.py            # API server and dashboard
README.md
```

---

# Setup Instructions

## 1. Clone the Repository

```
git clone <repo-url>
cd clara-ai-assignment
```

---

## 2. Create Virtual Environment

```
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```
pip install flask ollama
```

---

## 4. Start Ollama

Make sure Ollama is running locally:

```
ollama run phi3
```

The system uses the **Phi-3 local model** for zero-cost extraction.

---

# Running the Pipeline

The workflow can be executed through the API server.

Start the server:

```
python api_server.py
```

Server runs at:

```
http://127.0.0.1:8000
```

---

# API Endpoints

ENDPOINT              DESCRIPTION
/transcribe           transcribe audio recordings
/extract              extract structured account 
                      memo
/generate-agent.      generate retell agent spec
/update-agent         update agent with onboarding
                      data
/changelog            generate version changelog
/dashboard            view extracted accounts 
                      dashboard

Example:

```
http://127.0.0.1:8000/extract
```

---

# Dashboard

A simple dashboard is available at:

```
http://127.0.0.1:8000/dashboard
```

The dashboard displays extracted account data including:

* Account ID
* Company name
* Services
* Notes

---

# Output Files

For each account the pipeline generates:

### Account Memo

```
outputs/accounts/<account_id>/v1/account_memo.json
```

Contains structured data extracted from transcripts.

Example fields:

* company_name
* business_hours
* services_supported
* emergency_definition
* routing rules
* flow summaries

---

### Agent Specification

```
outputs/accounts/<account_id>/v1/agent_spec.json
```

Contains the draft configuration for a Retell voice agent.

Includes:

* agent prompt
* routing instructions
* call transfer behavior

---

### Version Updates

When onboarding updates occur:

```
outputs/accounts/<account_id>/v2/
```

The system generates updated agent configurations.

---

### Changelog

Changes between versions are stored in:

```
changelog/<account_id>_changes.md
```

This shows differences between **v1 and v2 agent configurations**.

---

# Key Design Decisions

* **Zero-cost architecture**
* Local LLM (Phi3 via Ollama)
* JSON-based storage for reproducibility
* Script-based pipeline for simplicity
* API layer for orchestration

---

# Known Limitations

* Extraction accuracy depends on transcript quality
* Smaller local LLM may occasionally miss fields
* No production database (local JSON storage used)

---

# Future Improvements

With production access the system could include:

* Supabase or PostgreSQL storage
* real time call ingestion
* Retell API integration
* improved UI dashboard
* monitoring and logging

---

# Author

Sumit Singh
B.Tech – Manipal University Jaipur

