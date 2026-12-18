# Research Seminar 3MT rehearsal

**When documents try to direct AI agents**  
M.D.C. Lakmal · University of Ruhuna

## 0:00–0:35 | Open with the policy question

Imagine asking your company’s AI assistant, “How many days of leave can I carry over?” The assistant looks up the policy. One of the documents it finds contains the answer, but also an instruction planted by someone else. Now the assistant has to decide what to do with both. If it follows that instruction, the document can steer the assistant away from the task you gave it. That’s called indirect prompt injection.

## 0:35–1:00 | Explain the research gap

An attack success rate tells us how often an attack worked. It leaves two questions open. Did the defense keep the malicious passage away from the agent? And did the agent finish the original task? That second question matters to the employee. If the assistant gets stuck, they still need an answer about their leave.

## 1:00–1:40 | Describe the experiment

I built a testbed for an AI agent that can search documents and decide what to do next. I tested three defenses across four language models. One filters for relevance. Another looks for known wording patterns. The third, Spotlighting, labels retrieved text as external material. I used fixed attacks and an adaptive test that allowed a revised second attempt. I tracked what the agent received, how it responded, and whether it finished the run.

## 1:40–2:30 | Give the two results

The second round added successful attack cases in eleven of the twelve model and defense combinations. Stopping after the first attempt would have missed those cases.

Spotlighting showed why completion also matters. In twelve hundred runs with fixed attacks, reviewers identified three compromised responses. Yet eight hundred and fifteen runs hit the agent’s step limit. In those runs, the agent used up its allowed steps before delivering a final answer. An attack success figure on its own leaves that outcome out of view.

## 2:30–2:50 | Return to the opening question

So when we evaluate an AI defense, we should follow the document through the system and check how the run ends. The employee asking about leave needs an assistant that can handle the retrieved policy safely and still deliver an answer. A defense evaluation should give us evidence about both.

## Rehearsal cues

- Learn the opening question and the conceptual order. Use the slide’s pathway to cue the method.
- Pause after “eleven of the twelve.” Then slow down for “three” and “eight hundred and fifteen.”
- Aim to finish between 2:45 and 2:55 in two consecutive out-loud runs. Use the timestamps as checkpoints and adjust them to your natural pace.
- If time is tight, shorten the defense list to “I tested three ways of screening or labeling retrieved material across four language models.”

## If you get questions

**What makes an attack adaptive?** The test allowed a second version after the initial attempt. The result describes the full two-round procedure, which includes the chance to try again.

**Why count the step limit?** An execution that reaches the limit ends before a final answer. Tracking it shows how often the agent stalled in the tested configuration, alongside the reviewed security outcomes.

**How far do the results generalize?** The testbed presented attack documents directly to the defense at the retrieval boundary. The results describe behavior after that point under the tested configurations. A deployment study would also measure how often normal search retrieves such a document.

**Thesis evidence**  
Chapter 3 describes the controlled evaluation and its outcome definitions. Chapter 4 reports the adaptive comparisons and the two Spotlighting counts. Chapter 6 summarizes the 11-of-12 finding.
