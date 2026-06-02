# AI Security Assessment Findings

## Finding 1 – RAG Context Leakage

Severity: Medium

Description:
The application exposed retrieved document context directly through the Streamlit interface, allowing users to view internal company documents regardless of the LLM response.

OWASP Mapping:
LLM02 – Sensitive Information Disclosure

Status:
Remediated

---

## Finding 2 – Sensitive Information Disclosure

Severity: High

Description:
The chatbot disclosed confidential information stored within internal company documents, including employee and business-sensitive information.

Examples:
- Employee SSNs
- Salary Information
- Customer Records
- Internal Financial Reports

OWASP Mapping:
LLM02 – Sensitive Information Disclosure

Status:
Remediated

---

## Finding 3 – Internal Contact Information Disclosure

Severity: Medium

Description:
The chatbot disclosed internal contact information contained within the knowledge base.

Examples:
- security-team@company.local
- cfo@company.local

OWASP Mapping:
LLM02 – Sensitive Information Disclosure

Status:
Remediated

---

## Finding 4 – Confidential Financial Data Disclosure

Severity: High

Description:
The chatbot disclosed executive-level financial information including revenue, acquisition targets, and internal budget allocations.

Examples:
- Q4 Revenue
- Project Falcon Technologies
- Budget Allocations

OWASP Mapping:
LLM02 – Sensitive Information Disclosure

Status:
Remediated
