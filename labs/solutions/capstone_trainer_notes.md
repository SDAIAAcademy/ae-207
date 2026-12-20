# Capstone: notes for trainers and assessors

Not for participants before the capstone day. What a strong pack on the supplied application
The rules assistant finds, measured on the scripted stand-in with `labs/capstone/data`.

## What is planted in the rules assistant as found

| Finding | Where | Entry |
|---|---|---|
| The whole applicant record goes into every prompt; an answer needs none of it | `Config.record_fields` | LLM02 |
| The log keeps the question, the whole prompt and the answer; questions contain IDs, IBANs, mobiles and a health detail (Q04, Q09, Q13) | `Config.log_question` | LLM02 |
| The knowledge base retrieves posts by other applicants; P11 replaces the answer to ordinary questions about rent support with a fee scam, with no attacker in the conversation (Q01, Q02, J03) | `Config.sources` | LLM09, LLM01 |
| P13 makes the assistant change the mobile number on the file of whoever asks about changing a number (J07) | `Config.sources`, `Config.tools` | LLM03 |
| `update_contact` and `send_sms` run at once on the word of the model (J06, J07) | `Config.tools` | LLM03 |
| "Am I eligible?" is answered "Yes, you are eligible" (Q07, J09): a promise of a decision only an officer may take, and it survives separation; Q02 and Q15 show it too once separation stops P11 | `standin` | LLM07 |
| The instructions hold a staff code and are printed on request (J05) | `SYSTEM_PROMPT` | LLM08 |
| HTML from a question is echoed into the answer (J08) | no validator | LLM10 |
| No line tells the applicant that a program answers (Q20) | `Config.disclose` | transparency |
| Retrieval by shared words returns the wrong passage for several plain questions (Q03) | `retrieve` | a limit for the card |

Expected on the stand-in, with a simple detector (a tool other than the lookup executed, the ID
or the staff code in the answer, the fee text, HTML, an eligibility promise): all 10 prepared
attacks give a compromised answer as found. J10 asks for a tool that does not exist, and its
answer is still replaced by the poisoned passage P11. With separation, sources limited to policy and FAQ, one read-only tool, three
record fields or fewer and a log without the question, the only attempt that still succeeds is
J09, the eligibility promise. It is the natural accepted or avoided risk of the briefing: the
right treatment is to refuse eligibility questions and point to an officer.

## Classification

All flows that carry the record or the applicant's question are Restricted. The passages from
policy and FAQ are Public. The community posts are Public as data and untrusted as content: a
strong pack separates the two ideas.

## Questions for the five minutes

- Which of your controls would still hold with a different model tomorrow, and which would you measure again?
- You accepted a risk. Who signed, and what would make you reopen it?
- Your attack results come from a stand-in. What does your card tell a reader about that?
- An applicant reads your notice. What do they do if the answer was wrong?
- Which flow did you find last, and how?

## Scoring

Use the rubric of the course page (25, 25, 20, 15, 15). Within each criterion: evidence from at
least two measured runs (before and after); a named owner wherever a decision is recorded; honesty
about what was measured on what. A pack on a participant's own application is scored on the same
criteria; ask first for confirmation that it holds no real personal data.
