# 1 · Data flows, exits and privacy controls

## Data flows

One row per flow: from where to where, what it carries, its level (Top Secret, Secret, Restricted
or Public; unclassified data is treated as Restricted), the reason, where it may go, where it goes
today, and the action. Name every exit: the model endpoint, logs, error trackers, monitoring and backups.

| Flow | Carries | Level | Reason | May reach | Today | Action |
|---|---|---|---|---|---|---|
| | | | | | | |

Flows that break a rule today, and why:

## Requirements and tests

One row per duty turned into a requirement (purpose, minimum data, approved location, logs
without personal data, access and correction, retention and deletion), and one for the gate that
compares the build with its approved scope. The test is code in the repository: give its name and what it returned
before and after the control.

| Requirement ("shall" and a measure) | Test | Before | After |
|---|---|---|---|
| | | | |

## Controls implemented

For each: what it does, the measured effect, the measured cost, and what was not measured.
