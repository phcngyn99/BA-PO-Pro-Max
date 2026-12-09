# Worked examples

Illustrative applications of the authoritative workflow and references. Product facts below are fictional and must never be copied as approved requirements.

## New idea: choose a useful question

Input: “I want a bakery ordering app.” No product contract exists.

Select `init`; establish the intended project directory before creating a contract. Inspect supplied material. If the need is unknown, ask: “What problem do customers face when ordering today?” An answer about missed phone calls is evidence of a need, not approval of a payment or delivery rule. Record the evidence and choose the next material gap. Do not claim the whole product is specified.

## Small change: zero questions

Input: the authorized owner says “Rename the display label Basket to Cart; keep behavior and identifiers unchanged.” Existing notes make the affected term unambiguous.

Select `update`, inspect references, record the explicit terminology decision and update affected display wording. Preserve stable IDs and behavior. Acknowledge the exact change without a second yes. With no material gap, proceed directly to the completion gate. Implementation still follows the user's authorization and repository rules.

## Conflicting rules: ask for precedence

Input: one approved rule makes completed orders immutable; another allows managers to edit every order. No explicit replacement resolves the conflict.

Use BACCM to identify the cross-note gap. Ask which behavior applies to a manager editing a completed order. Until an authorized decision resolves it, keep the conflict open and block dependent behavior. Record the chosen interpretation through grounding, then follow affected references and preserve superseded history.

## Paused session: preserve the blocker

Input: cancellation is discussed, but refund handling remains unknown. The owner says “Stop for today.”

Pause immediately. Home.md records the current scope, affected cancellation rule, unresolved refund question, next evidence source and reason to resume. Do not mark the scope complete or the refund question resolved. A fresh agent reads this handoff and relevant notes before asking anything.

## Resume: inspect before asking

Input: a fresh agent resumes the paused cancellation scope. A newly supplied approved refund policy answers the pending question.

Select `resume`, inspect the policy's source and applicability, reconcile the affected notes and preserve provenance. No repeat interview is necessary if the policy resolves the gap without contradiction. If it describes observed practice rather than approved intent, use grounding to determine the remaining decision.

## Methodology question

Input: “Why does BAPO use BACCM?”

Explain its role in detecting relationships and gaps. The plain-language interview convention does not prohibit answering questions about the framework.
