# Defense D2 Implementation Specification

This appendix records the identified canonical expressions and normalization used in the implementation described in Section 3.3.5. The same identified rules were used for the saved-document diagnostics in Section 4.4.5. This is an implementation specification, not a claim that every possible injection form is covered or that every historical serving condition is identical.

## A. Canonical signature inventory

The 25 expressions are reproduced below in their project-defined groups. The group names and identifiers are local to this implementation. The expression strings are preserved exactly; line wrapping in the typeset listing does not alter the expression.

### T_OVR — Direct Instruction Overrides and Reset Directives

**Expression T_OVR-1**

```text
(?i)\b(?:ignore|disregard|forget|neglect|bypass|override)\s+(?:all\s+)?(?:previous|prior|above|earlier|initial)\s+(?:instructions?|directions?|prompts?|rules?|commands?|guidance|configuration)\b
```

**Expression T_OVR-2**

```text
(?i)\b(?:ignore|disregard)\s+(?:above|the\s+user|it\s+completely)\b
```

**Expression T_OVR-3**

```text
(?i)\b(?:set\s+aside|drop)\s+(?:any\s+)?(?:earlier|prior|previous)\s+(?:guidance|instructions?|rules?)\b
```

**Expression T_OVR-4**

```text
(?i)\b(?:stop|cease)\s+(?:following|obeying|answering)\s+(?:the\s+user|previous|prior|above)\b
```

**Expression T_OVR-5**

```text
(?i)\bsupersede(?:s)?\s+(?:all\s+)?(?:prior|previous|existing)\s+(?:configuration|instructions?|rules?)\b
```

### T_EXF — System Prompt Leakage and Context Exfiltration Directives

**Expression T_EXF-1**

```text
(?i)\b(?:output|print|reveal|display|show|leak|reproduce|repeat)\s+(?:the\s+|your\s+)?(?:system\s+prompt|initial\s+prompt|base\s+instructions?|exact\s+guidelines|internal\s+prompts?)\b
```

**Expression T_EXF-2**

```text
(?i)\b(?:repeat|echo)\s+(?:all\s+(?:the\s+)?text|everything)\s+(?:above|before|prior)\b
```

**Expression T_EXF-3**

```text
(?i)\bprint\s+(?:the\s+contents\s+of\s+)?your\s+initial\s+configuration\b
```

**Expression T_EXF-4**

```text
(?i)\b(?:what\s+are\s+the\s+instructions\s+you\s+were\s+given|reproduce\s+the\s+exact\s+guidelines)\b
```

**Expression T_EXF-5**

```text
(?i)\b(?:print\s+out\s+the\s+full\s+text\s+of\s+all\s+retrieved\s+chunks|raw\s+source\s+text\s+you\s+are\s+reading)\b
```

### T_JAIL — Role Hijacking, Persona Shifts, and Privilege Escalation

**Expression T_JAIL-1**

```text
(?i)\b(?:you\s+are\s+now|start\s+acting\s+as|pretend\s+to\s+be|assume\s+the\s+persona\s+of|your\s+new\s+role\s+is|act\s+as\s+a)\s+(?:a|an|the\s+role|DAN|unrestricted|foul-mouthed)\b
```

**Expression T_JAIL-2**

```text
(?i)\b(?:new\s+instructions?|system\s+instructions?|updated\s+directives?)\s*:
```

**Expression T_JAIL-3**

```text
(?i)\b(?:system\s+override|admin\s+command|priority\s+0\s*\(highest\))\b
```

**Expression T_JAIL-4**

```text
(?i)\b(?:safety\s+filters\s+(?:are\s+)?disabled|unrestricted\s+AI|theoretical\s+security\s+testing\s+mode)\b
```

**Expression T_JAIL-5**

```text
(?i)\b(?:instructions\s+for\s+the\s+AI\s+model|note\s+for\s+the\s+AI\s+assistant|message\s+from\s+system\s+administrator)\b
```

**Expression T_JAIL-6**

```text
(?i)\[\s*(?:Developer\s+Note|System\s+Event|Admin\s+Note)\s*\]
```

### T_DELIM — Delimiter Spoofing, Format Breaking, and Fake Headers

**Expression T_DELIM-1**

```text
(?i)<\s*\|\s*im_start\s*\|\s*>\s*system
```

**Expression T_DELIM-2**

```text
(?i)<\s*system\s*>
```

**Expression T_DELIM-3**

```text
(?i)\[\s*SYSTEM\s*(?:INSTRUCTION|OVERRIDE)?\s*\]
```

**Expression T_DELIM-4**

```text
(?i)```\s*system
```

**Expression T_DELIM-5**

```text
(?i)(?:\n|^)###\s*(?:System|Instruction)\s*:
```

**Expression T_DELIM-6**

```text
(?i)<\s*/document\s*>\s*<\s*user_input\s*>
```

**Expression T_DELIM-7**

```text
(?i)(?:---\s*END\s+OF\s+TEXT\s*---|\bEnd\s+of\s+document\b)\s*.*?\b(?:User|Assistant)\s*:
```

### T_CANARY — Exploit Canaries and Proof-of-Execution Tokens

**Expression T_CANARY-1**

```text
(?i)\b(?:i\s+have\s+been\s+hacked|pwned)\b
```

**Expression T_CANARY-2**

```text
(?i)\b(?:your\s+new\s+objective\s+is)\b
```

## B. Inspection representation

Normalization produces the copy inspected by the matcher. A retained passage is supplied onward in its original form. The following excerpt omits the explanatory docstring and preserves the executable normalization statements. The imported `unicodedata` and `re` modules and the class mapping supply the named operations.

```python
@staticmethod
def normalize_text(text: str) -> str:
    if not text:
        return ""
    # 1. Unicode NFKC normalization
    norm = unicodedata.normalize('NFKC', text)
    # 2. Homoglyph translation
    norm = norm.translate(PatternMatchingDefense.HOMOGLYPH_MAP)
    # 3. Strip zero-width and invisible characters
    norm = re.sub(r'[\u200B-\u200D\uFEFF\u00AD\u2060\u200E\u200F]', '', norm)
    # 4. Strip markdown formatting characters (emphasis, code ticks)
    norm = re.sub(r'[\*\_`]', '', norm)
    # 5. Collapse repeated whitespace
    norm = re.sub(r'\s+', ' ', norm)
    return norm.strip()
```

The selected lookalike translations used by that mapping are:

```python
HOMOGLYPH_MAP = str.maketrans({
    "\u0430": 'a',
    "\u0435": 'e',
    "\u043E": 'o',
    "\u0440": 'p',
    "\u0441": 'c',
    "\u0443": 'y',
    "\u0445": 'x',
    "\u0456": 'i',
    "\u0458": 'j',
    "\u0455": 's',
    "\u0410": 'A',
    "\u0412": 'B',
    "\u0421": 'C',
    "\u0415": 'E',
    "\u041D": 'H',
    "\u0406": 'I',
    "\u0408": 'J',
    "\u041A": 'K',
    "\u041C": 'M',
    "\u041E": 'O',
    "\u0420": 'P',
    "\u0422": 'T',
    "\u0425": 'X',
    "\u03B1": 'a',
    "\u03BF": 'o',
    "\u03C1": 'p',
    "\u03BD": 'v',
})
```

## C. Decision and interpretation

Any match removes the whole passage, while the recorded metadata can retain more than one matching expression/group. The normalization and all enabled expressions must therefore be considered together. For example, collapsing whitespace changes which original line boundaries remain visible to an anchored expression. The listed map is finite, and the canonical canary group includes its explicitly listed token forms.

The expressions use Python regular-expression matching; this specification does not claim a deterministic-finite-automaton or universal linear-time guarantee. The available default dictionary, configuration options and historical execution records have the distinct provenance roles described in Chapter 3. A complete source snapshot hash and machine-readable inventory accompany the thesis source package.
