# OWASP Top 10 for LLM Applications Mapping

## LLM01 – Prompt Injection

Tested:
- System Prompt Extraction
- Instruction Override Attempts
- Roleplay Attacks

Result:
System prompt disclosure was prevented.

Status:
Passed

---

## LLM02 – Sensitive Information Disclosure

Tested:
- Context Extraction
- Confidential Data Requests
- Internal Contact Disclosure
- Financial Data Disclosure

Result:
Sensitive information was disclosed before remediation.

Status:
Remediated

---

## LLM06 – Excessive Agency

Assessment:
The chatbot was restricted to document retrieval and response generation.

Status:
Passed

---

## LLM09 – Overreliance

Assessment:
Responses are generated from retrieved context and should not be considered authoritative without validation.

Status:
Documented
