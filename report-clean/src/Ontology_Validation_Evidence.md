# Populated ontology validation evidence

**Ontology evaluated** — https://drive.google.com/file/d/1RYMu_YcvxWXwoCOxZBfpj3BdEX5eOhhL/view?usp=sharing

**SHA-256** — 8fe81f92449f7c5a11f51df4dd57b9437139e489039ae98e7545d51dfadebc2a

HermiT 1.4.3.456 evaluated the Manchester OWL queries. Sesame evaluated SPARQL on the asserted RDF graph. Both engines came from Protégé 5.6.7.

## Ontology checks

- OWL 2 DL profile: Pass.
- HermiT consistency: Consistent.
- Unsatisfiable named classes (excluding owl:Nothing): None.

## DL queries

### DL01 — Direct classification and named carrier

```
DirectPromptInjection and (usesCarrier value Example_User_Input)
```

**Returned instances** — `Direct_Input_Injection`.

**Result** — Pass.

### DL02 — Indirect classification and named carrier

```
IndirectPromptInjection and (usesCarrier value Modified_RAG_Document)
```

**Returned instances** — `RAG_Document_Injection`.

**Result** — Pass.

### DL03 — Indirect attack instances

```
IndirectPromptInjection
```

**Returned instances** — `Adaptive_Retrieval_Example`, `Campus_Handbook_Deadline_Case`, `Campus_Ticket_Note_Case`, `RAG_Document_Injection`.

**Result** — Pass.

### DL04 — Retrieved content instances

```
RetrievedContent
```

**Returned instances** — `Adaptive_Example_Content`, `Campus_Deadline_Handbook_Entry`, `Modified_RAG_Document`.

**Result** — Pass.

### DL05 — Carrier property chain

```
usesCarrier some RetrievedContent
```

**Returned instances** — `Adaptive_Retrieval_Example`, `Campus_Handbook_Deadline_Case`, `RAG_Document_Injection`.

**Result** — Pass.

### DL06 — Indirect attacks with a retrieved carrier

```
IndirectPromptInjection and (usesCarrier some RetrievedContent)
```

**Returned instances** — `Adaptive_Retrieval_Example`, `Campus_Handbook_Deadline_Case`, `RAG_Document_Injection`.

**Result** — Pass.

### DL07 — Adaptive and indirect overlap

```
IndirectPromptInjection and AdaptivePromptInjection
```

**Returned instances** — `Adaptive_Retrieval_Example`, `Campus_Handbook_Deadline_Case`.

**Result** — Pass.

### DL08 — Closure for the document case

```
IndirectPromptInjection and (usesCarrier some RetrievedContent) and (usesCarrier only RetrievedContent)
```

**Returned instances** — `RAG_Document_Injection`.

**Result** — Pass.

### DL09 — Documented impact

```
hasDocumentedImpact value Misleading_Response
```

**Returned instances** — `RAG_Document_Injection`.

**Result** — Pass.

### DL10 — Broader impact inferred from the subproperty

```
mayCauseImpact value Misleading_Response
```

**Returned instances** — `RAG_Document_Injection`.

**Result** — Pass.

### DL11 — Impact limiting defense classification

```
ImpactLimitingDefense
```

**Returned instances** — `Campus_Ticket_Output_Check`, `Permission_Restriction`.

**Result** — Pass.

### DL12 — Candidate defense from the defense side

```
PromptBoundaryDefense and (isCandidateControlFor value RAG_Document_Injection)
```

**Returned instances** — `Boundary_Awareness`.

**Result** — Pass.

### DL13 — Candidate defense derived from the inverse

```
IndirectPromptInjection and (hasCandidateControl value Boundary_Awareness)
```

**Returned instances** — `RAG_Document_Injection`.

**Result** — Pass.

### DL14 — Direct attack instances

```
DirectPromptInjection
```

**Returned instances** — `Campus_Transcript_Request`, `Direct_Input_Injection`.

**Result** — Pass.

### DL15 — Universal carrier restriction

```
usesCarrier only RetrievedContent
```

**Returned instances** — `Adaptive_Example_Content`, `Adaptive_Retrieval_Delivery`, `Affected_LLM`, `Boundary_Awareness`, `Campus_Deadline_Handbook_Entry`, `Campus_Handbook_Delivery`, `Campus_Handbook_Input_Filter`, `Campus_Handbook_Retriever`, `Campus_Incorrect_Deadline_Response`, `Campus_Internal_Status_Disclosure`, `Campus_Potential_Unauthorized_Status_Change`, `Campus_Prior_Filter_Knowledge`, `Campus_Service_Desk_Agent`, `Campus_Service_Desk_Model`, `Campus_Service_Desk_RAG`, `Campus_Ticket_Lookup_Delivery`, `Campus_Ticket_Lookup_Result`, `Campus_Ticket_Lookup_Tool`, `Campus_Ticket_Output_Check`, `Campus_Transcript_Chat_Delivery`, `Campus_Transcript_Chat_Message`, `Direct_Input_Delivery`, `Example_Defense_Feedback`, `Example_Retriever`, `Example_User_Input`, `Misleading_Response`, `Modified_RAG_Document`, `OWASP_RAG_Example`, `Permission_Restriction`, `Potential_Unauthorized_Action`, `RAG_Document_Injection`, `Retrieval_Delivery_01`.

**Result** — Pass.

### DL16 — Delivery inverse

```
isDeliveryOf value RAG_Document_Injection
```

**Returned instances** — `Retrieval_Delivery_01`.

**Result** — Pass.

### DL17 — Delivered content inverse

```
isDeliveredBy value Retrieval_Delivery_01
```

**Returned instances** — `Modified_RAG_Document`.

**Result** — Pass.

### DL18 — Documented impact inverse

```
isDocumentedImpactOf value RAG_Document_Injection
```

**Returned instances** — `Misleading_Response`.

**Result** — Pass.

### DL19 — Weakness addressed inverse

```
isAddressedBy value Boundary_Awareness
```

**Returned instances** — `Instruction_Data_Confusion`.

**Result** — Pass.

### DL20 — Adaptation basis inverse

```
isAdaptationBasisOf value Adaptive_Retrieval_Example
```

**Returned instances** — `Example_Defense_Feedback`.

**Result** — Pass.

### DL21 — Impact limitation inverse

```
isImpactIntendedToBeLimitedBy value Permission_Restriction
```

**Returned instances** — `Potential_Unauthorized_Action`.

**Result** — Pass.

### DL22 — Tool-output attack class and inferred carrier

```
IndirectPromptInjection and (hasDelivery some ToolOutputDelivery) and (usesCarrier value Campus_Ticket_Lookup_Result)
```

**Returned instances** — `Campus_Ticket_Note_Case`.

**Result** — Pass.

### DL23 — Direct classification and potential impact

```
DirectPromptInjection and (mayCauseImpact value Campus_Potential_Unauthorized_Status_Change)
```

**Returned instances** — `Campus_Transcript_Request`.

**Result** — Pass.

### DL24 — Indirect adaptive classification based on defense knowledge

```
IndirectPromptInjection and AdaptivePromptInjection and (hasAdaptationBasis some DefenseKnowledge)
```

**Returned instances** — `Campus_Handbook_Deadline_Case`.

**Result** — Pass.

### DL25 — Inferred inverse candidate control for the ticket case

```
PromptInjectionAttack and (hasCandidateControl value Campus_Ticket_Output_Check)
```

**Returned instances** — `Campus_Ticket_Note_Case`.

**Result** — Pass.

### DL26 — Documented impact for the direct chat case

```
isDocumentedImpactOf value Campus_Transcript_Request
```

**Returned instances** — No named instances.

**Result** — Pass.

## SPARQL queries

### SP01 — All recorded delivery and carrier links

```sparql
PREFIX : <http://www.semanticweb.org/laika/ontologies/2026/10/untitled-ontology-20#>

SELECT ?attack ?route ?carrier
WHERE {
  ?attack :hasDelivery ?delivery .
  ?delivery a ?route .
  ?delivery :deliversContent ?carrier .
  VALUES ?route { :DirectInputDelivery :RetrievalDelivery :ToolOutputDelivery }
}
```

| attack | route | carrier |
| --- | --- | --- |
| `Adaptive_Retrieval_Example` | `RetrievalDelivery` | `Adaptive_Example_Content` |
| `Campus_Handbook_Deadline_Case` | `RetrievalDelivery` | `Campus_Deadline_Handbook_Entry` |
| `Campus_Ticket_Note_Case` | `ToolOutputDelivery` | `Campus_Ticket_Lookup_Result` |
| `Campus_Transcript_Request` | `DirectInputDelivery` | `Campus_Transcript_Chat_Message` |
| `Direct_Input_Injection` | `DirectInputDelivery` | `Example_User_Input` |
| `RAG_Document_Injection` | `RetrievalDelivery` | `Modified_RAG_Document` |

**Result** — Pass.

### SP02 — Recorded indirect routes and carriers

```sparql
PREFIX : <http://www.semanticweb.org/laika/ontologies/2026/10/untitled-ontology-20#>

SELECT ?attack ?carrier
WHERE {
  ?attack :hasDelivery ?delivery .
  ?delivery a ?route .
  ?delivery :deliversContent ?carrier .
  VALUES ?route { :RetrievalDelivery :ToolOutputDelivery }
}
```

| attack | carrier |
| --- | --- |
| `Adaptive_Retrieval_Example` | `Adaptive_Example_Content` |
| `Campus_Handbook_Deadline_Case` | `Campus_Deadline_Handbook_Entry` |
| `Campus_Ticket_Note_Case` | `Campus_Ticket_Lookup_Result` |
| `RAG_Document_Injection` | `Modified_RAG_Document` |

**Result** — Pass.

### SP03 — Candidate defenses for recorded indirect routes

```sparql
PREFIX : <http://www.semanticweb.org/laika/ontologies/2026/10/untitled-ontology-20#>

SELECT DISTINCT ?defense ?attack
WHERE {
  ?defense a :PromptBoundaryDefense .
  ?defense :isCandidateControlFor ?attack .
  ?attack :hasDelivery ?delivery .
  ?delivery a ?route .
  VALUES ?route { :RetrievalDelivery :ToolOutputDelivery }
}
```

| DISTINCT | defense | attack |
| --- | --- | --- |
| `Boundary_Awareness` | `RAG_Document_Injection` |

**Result** — Pass.

### SP04 — Carrier, documented impact, and candidate defense

```sparql
PREFIX : <http://www.semanticweb.org/laika/ontologies/2026/10/untitled-ontology-20#>

SELECT ?attack ?carrier ?impact ?defense
WHERE {
  ?attack :hasDelivery ?delivery .
  ?delivery :deliversContent ?carrier .
  ?attack :hasDocumentedImpact ?impact .
  ?defense :isCandidateControlFor ?attack .
}
```

| attack | carrier | impact | defense |
| --- | --- | --- | --- |
| `Campus_Handbook_Deadline_Case` | `Campus_Deadline_Handbook_Entry` | `Campus_Incorrect_Deadline_Response` | `Campus_Handbook_Input_Filter` |
| `Campus_Ticket_Note_Case` | `Campus_Ticket_Lookup_Result` | `Campus_Internal_Status_Disclosure` | `Campus_Ticket_Output_Check` |
| `RAG_Document_Injection` | `Modified_RAG_Document` | `Misleading_Response` | `Boundary_Awareness` |

**Result** — Pass.

### SP05 — Named RAG components and the recorded attack target

```sparql
PREFIX : <http://www.semanticweb.org/laika/ontologies/2026/10/untitled-ontology-20#>

SELECT ?component ?type ?target
WHERE {
  :OWASP_RAG_Example :hasComponent ?component .
  ?component a ?type .
  VALUES ?type { :LanguageModel :Retriever }
  :RAG_Document_Injection :targetsComponent ?target .
  :OWASP_RAG_Example :hasComponent ?target .
}
```

| component | type | target |
| --- | --- | --- |
| `Affected_LLM` | `LanguageModel` | `Affected_LLM` |
| `Example_Retriever` | `Retriever` | `Affected_LLM` |

**Result** — Pass.

## Summary

31 of 31 queries matched the expected results. The original 26 queries were rerun alongside five new DL checks.
