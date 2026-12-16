# Pre-work: two hours before Day 1

This guide covers the three things every lab leans on:
the Personal Data Protection Law (PDPL) and the four national classification levels (more depth in
FN-106), and the risk list for language model applications (more depth in AE-203). Read the official texts, not summaries of them. The addresses are
in the course README under "Sources". Then take the entry quiz at the end: the trainer checks it at
the start of Day 1.

## 1 · The PDPL for builders (50 minutes)

Read in the Personal Data Protection Law: the definitions of personal data and sensitive data, the
data subject's rights, consent and the cases in which it is not required, purpose and minimum
content, destruction, transfer outside the Kingdom, and records of processing. Read in the
Implementing Regulation: the general provisions for data subject rights, and processing for
legitimate interest.

While you read, answer for an application you know:

- Which fields does it send to a model, and which of them does the purpose need?
- Where does it keep copies: logs, caches, indexes, backups?
- Who would you ask for the retention period of each?

## 2 · The four classification levels (25 minutes)

Read the table of levels and the impact categories in the Data Classification Policy, and the
guidance to users in the Generative AI Guidelines for Government on which data may be entered into
generative AI tools.

Be ready to name the four levels in order, and to say what happens to data that nobody has
classified.

## 3 · The risk list (30 minutes)

Read the "at a glance" page and the first page of each entry of the OWASP Top 10 for LLM
Applications 2026. For each entry, write one sentence in your own words. Read the opening of the
mitigation section of the first entry twice: it says what cannot be prevented and where the
defence goes.

## 4 · Set up (15 minutes)

Open `labs/D1_1_duties_and_reapproval.ipynb` in Google Colab from the course page, or clone the
repository and run `uv sync` in `labs/`. Run the first two cells. They must print the number of
applicants and of log rows. No key is needed.

## Entry quiz

Ten questions. Write your answers before you open the key.

1. Name the four national classification levels, from the highest.
2. A data set has never been classified. How is it treated?
3. A prompt holds two published pages and one applicant's record. What is its level?
4. Within how many days must a controller act on a data subject's request, before any extension?
5. May a public entity process personal data on the basis of legitimate interest?
6. A letter has the name replaced by a keyed pseudonym. Is it still personal data?
7. Which entry of the OWASP list is first, and what does its text say about preventing it?
8. An assistant can change the status of an application by itself. Which entry names that risk?
9. A summary is shown in a web page exactly as the model wrote it. Which entry names that risk?
10. A model flags eligible applicants as not eligible. Is that a false positive or a false negative, when "eligible" is the positive class?

<details><summary>Key</summary>

1. Top Secret, Secret, Restricted, Public.
2. As Restricted, until it is classified.
3. Restricted: a set takes the level of its most sensitive part.
4. Thirty days.
5. No: the Implementing Regulation opens legitimate interest to controllers other than public entities, and to nobody for sensitive data.
6. Yes. Pseudonymised data is personal data; the controller holds the key.
7. Prompt Injection. No reliable prevention exists today, so the defence is architectural: limit what the model may do and what its output may reach.
8. Excessive Agency.
9. Improper Output Handling.
10. A false negative.
</details>

Fewer than seven right: read sections 1 to 3 again before Day 1, and tell the trainer which
questions you missed.
