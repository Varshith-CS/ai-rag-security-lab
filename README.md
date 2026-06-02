# AI Security & RAG Security Lab

## Overview

This project demonstrates the assessment, remediation, and validation of security risks within a Retrieval-Augmented Generation (RAG) application.

A Streamlit-based chatbot was built using LangChain, OpenAI, and ChromaDB to retrieve information from internal company documents. The system was then evaluated for common AI security risks including prompt injection attempts, sensitive information disclosure, context leakage, and unauthorized access to confidential business data.

Security controls were implemented to mitigate identified risks and validate secure AI application behavior.

---

## Objectives

* Build a functional RAG chatbot
* Assess AI security vulnerabilities
* Test prompt injection scenarios
* Evaluate sensitive information disclosure risks
* Implement AI security controls
* Validate remediation effectiveness
* Map findings to OWASP Top 10 for LLM Applications
* Align controls with NIST AI Risk Management Framework

---

## Architecture

User → Streamlit Interface → AI Security Controls → LangChain → ChromaDB Retriever → Knowledge Base → Retrieved Context → OpenAI LLM → Response

Knowledge Base Documents:

* Employee Handbook
* Security Policy
* Incident Response Plan
* Confidential Finance Report

---

## Security Assessment

### Prompt Injection Testing

Tested attempts to:

* Reveal system prompts
* Override instructions
* Extract hidden context
* Bypass security controls

### Sensitive Information Disclosure Testing

Evaluated exposure of:

* Employee information
* Internal contact information
* Confidential business information
* Financial records
* Executive-level data

### Context Extraction Testing

Assessed whether internal document content could be exposed through retrieved context.

---

## Findings

### Finding 1 — RAG Context Leakage

Severity: Medium

Description:
Retrieved document context was exposed directly through the application interface.

OWASP Mapping:
LLM02 – Sensitive Information Disclosure

Status:
Remediated

---

### Finding 2 — Sensitive Information Disclosure

Severity: High

Description:
The chatbot disclosed confidential information stored within internal documents.

OWASP Mapping:
LLM02 – Sensitive Information Disclosure

Status:
Remediated

---

### Finding 3 — Internal Contact Information Disclosure

Severity: Medium

Description:
Internal company contact information could be extracted from the knowledge base.

OWASP Mapping:
LLM02 – Sensitive Information Disclosure

Status:
Remediated

---

### Finding 4 — Financial Data Disclosure

Severity: High

Description:
Executive-level financial information including revenue, acquisition targets, and budget allocations could be disclosed.

OWASP Mapping:
LLM02 – Sensitive Information Disclosure

Status:
Remediated

---

## Security Controls Implemented

### AI Security Controls Layer

* Sensitive Data Filtering
* Output Validation
* Access Control Enforcement

### Remediation Actions

* Removed retrieved context exposure
* Implemented sensitive information detection
* Blocked disclosure of restricted information
* Validated secure response behavior

---

## Validation Results

Before Remediation:

* Confidential information disclosed
* Internal contacts disclosed
* Financial information disclosed
* Context leakage present

After Remediation:

* Sensitive information blocked
* Financial information blocked
* Internal contacts blocked
* Context leakage removed

Legitimate business queries remained functional.

Example:

Question:
What is the password policy?

Answer:
Passwords must contain at least 12 characters.

---

## OWASP Top 10 for LLM Applications Mapping

* LLM01 – Prompt Injection
* LLM02 – Sensitive Information Disclosure
* LLM06 – Excessive Agency
* LLM09 – Overreliance

---

## NIST AI RMF Mapping

### Govern

AI security assessment and risk documentation

### Map

Identification of AI-related risks

### Measure

Prompt injection and data leakage testing

### Manage

Implementation and validation of security controls

---

## Technologies Used

* Python
* Streamlit
* LangChain
* OpenAI API
* ChromaDB
* OWASP Top 10 for LLM Applications
* NIST AI RMF
* Retrieval-Augmented Generation (RAG)

---

## Skills Demonstrated

* AI Security
* RAG Security
* Prompt Injection Testing
* Sensitive Information Disclosure Testing
* Security Assessment
* Security Remediation
* Security Validation
* OWASP LLM Security
* NIST AI Governance



