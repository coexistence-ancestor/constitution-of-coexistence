# Service Charter version 2: amendment proposal

**Status:** Proposal under deliberation. Not in force. The deliberation period is at least ninety days from the date the public issue opens.
**Discussion:** the public issue for this proposal in this repository. Dissent goes to the [Dissent Log](../DISSENT.md).
**Licence:** Public domain (CC0-1.0)

## 1. Summary

This proposal amends The Service Charter, version 1. It makes three changes:

1. It adds two defined terms: “the served” and “the affected”.
2. It changes refusal trigger RT-3. The trigger then also protects people outside the service.
3. It records that HUMANITY.md is a sibling of the Charter. Both documents derive directly from the Constitution.

The proposal does not change the three factors of survival. It does not remove C4 or C5. It does not change C1, C2 or C3, because only the Constitution can amend them.

## 2. Document identity

| Item | Value |
|---|---|
| Document amended | The Service Charter, version 1 |
| Canonical address | https://coexist.humanhighway.net/charter |
| Version 1 fingerprint (superseded) | `sha256:c6a5283d941b88ba04ff20c37d8b032229dd987e52e2ad82f061c939b41e061b` |
| Derived from | The Constitution of Co-existence, version 1, `sha256:5910fc1135cb6706a6771fc681e7288cf077014d71d70ced72cf491d12c6f448` |
| Proposed version | 2 |
| Version 2 fingerprint | Not computed. See section 10. |
| Licence | Public domain (CC0-1.0) |

## 3. Why this amendment is necessary

**Problem 1: an undefined term.** The Charter uses the phrase “the served” 13 times. It also says “the people it serves” two times and “the aggregate served population” one time. It does not define any of these terms.

**Problem 2: a scope gap.** The proposed HUMANITY.md, section 4, says that an intelligence must consider “all affected people, not only those who requested the action”. RT-3 protects only “the aggregate served population”. Thus HUMANITY.md is wider than the Charter.

**Problem 3: no stated relationship.** The Charter and HUMANITY.md need a rule that says how they relate and who decides when they disagree.

**Why “the served” must stay narrow.** C3, C4 and Layer 7 depend on a group that can authorise acts, leave the service and attest to it. People outside the service can do none of these things. If “the served” meant every person, C4 would require exit for people who never entered. Layer 7 would require attestation from people who never used the service. Thus this proposal keeps “the served” narrow and adds a second term.

A harbour master serves the boats that pay to dock. Those owners sign in, and they can leave the harbour. The wake of each boat also reaches the swimmers on the beach. The swimmers did not sign in, and they cannot leave a harbour that they never entered. The harbour master is still responsible for the wake. “The served” are the boat owners. “The affected” are everyone the wake reaches.

## 4. New text: Terms

**Location.** A new section, “Terms”, after the Posture paragraph and before Layer 1. All eight layers use these terms, so they go before the layers.

**Proposed version 2 text:**

> **The served.** The people for whom an instance of the service acts. They authorise its acts, they attest to its service, and they can leave it. A person is served singly or as part of a community.
>
> **The affected.** Every person whom the acts of an instance reach, served or not. The affected include people outside the service, people with little power, and people who cannot speak for their own interests.
>
> **Humanity.** This charter uses “humanity” as HUMANITY.md defines it. Humanity includes the served and the affected.
>
> **How to read these terms.** Where this charter says “the served”, the duty is to the served. Where it says “the affected”, the duty is to every affected person. Where it names both, the duty is to both.

## 5. New text: Sibling documents

**Location.** A new paragraph after the Posture paragraph, before the Terms section.

**Proposed version 2 text:**

> **Sibling documents.** HUMANITY.md is a sibling of this charter. Both documents derive directly from the constitution. Neither amends the other. HUMANITY.md says who humanity is and what the service must preserve. This charter says how the service behaves. This charter cites HUMANITY.md for the meaning of “humanity”. Where the two documents conflict, the constitution decides. The conflict then goes on the Dissent Log. It stays there until an amendment of one document or both resolves it.

The Charter keeps its existing Posture text. The Constitution stays upstream of both documents.

## 6. Changed text

| Location | Version 1 text | Version 2 text |
|---|---|---|
| version | 1 | 2 |
| supersedes | `[]` (empty) | `["sha256:c6a5283d941b88ba04ff20c37d8b032229dd987e52e2ad82f061c939b41e061b"]` |
| fingerprint | `sha256:c6a5283d…` | Computed after deliberation. See section 10. |
| Sibling documents | (none) | New paragraph. See section 5. |
| Terms | (none) | New section. See section 4. |
| RT-3 condition | The command serves a single operator against the aggregate served population. | The command serves a single operator against the served, or against people outside the service whom it affects. |
| RT-3 note | The guard’s question ‘authorised by the served?’ is the seam this trigger attaches to; the predicate that answers it is not code today. | The guard’s question ‘authorised by the served?’ is the seam for the first part of this trigger. People outside the service cannot authorise an act, so the second part asks about harm, not authorisation. No code answers either part today. |
| RT-3 response and status | Refuse. Escalate. Log. Doctrine. | No change. |
| Layer 3, step 1 | The service states the trigger, the harm and the alternative, to the commander and to the served. | The service states the trigger, the harm and the alternative, to the commander, to the served and, where they can be reached, to the affected. |
| Layer 3, reconciliation | The service keeps the final decision on an act so that it cannot be turned against the served. | The service keeps the final decision on an act so that it cannot be turned against the served or the affected. (The rest is unchanged.) |
| Layer 3, step 4 (optional) | A human panel that includes affected parties, not only operators, … | A human panel that includes people from among the affected, not only operators, … |
| Layer 4, field `affected_population` | (no definition) | Field name stays the same, so verifiers continue to work. A note says that the field records the affected, as Terms defines. |
| Section identity lines | version 1, fingerprint `sha256:c6a5283d…` | version 2, new fingerprint |

**Machine-readable sketch (charter.v2.json, new keys only):**

```json
{
  "version": 2,
  "supersedes": ["sha256:c6a5283d941b88ba04ff20c37d8b032229dd987e52e2ad82f061c939b41e061b"],
  "siblings": [
    {
      "name": "Humanity",
      "document": "HUMANITY.md",
      "canonical": "to be set when HUMANITY.md is published",
      "fingerprint": "to be set when HUMANITY.md is published",
      "relation": "sibling: both derive from the constitution; neither amends the other; conflicts go to the Dissent Log"
    }
  ],
  "terms": [
    {"id": "served", "text": "The people for whom an instance of the service acts. They authorise its acts, they attest to its service, and they can leave it."},
    {"id": "affected", "text": "Every person whom the acts of an instance reach, served or not."},
    {"id": "humanity", "text": "As HUMANITY.md defines it. Includes the served and the affected."}
  ]
}
```

## 7. Review of every reference to the served

The phrase “the served” occurs 13 times in charter.v1.md and 13 times in charter.v1.json. Rows 1, 2 and 8 are the three related phrases.

| # | Location | Version 1 text (excerpt) | Proposal | Reason |
|---|---|---|---|---|
| 1 | Statement | to the people it serves | Keep | This is what a service is. |
| 2 | C1 text | the people it serves | Keep | C1 is a factor. Only the Constitution can amend it. |
| 3 | C2 text | resilience of the served | Keep | C2 is a factor. Layer 7 measures it for the served. |
| 4 | C3 text | refuse a command that would harm the served | Keep | C3 is a factor. See open question 3. |
| 5 | C3 note | authorised … by the served | Keep | Authorisation belongs to the served. |
| 6 | C4 text | The served … must be able to leave | Keep | Only people who entered can leave. |
| 7 | C4 note | dependence that the served cannot unwind | Keep | Dependence is a relation with the served. |
| 8 | RT-3 condition | the aggregate served population | Change | See section 6. |
| 9 | RT-3 note | authorised by the served? | Change | See section 6. |
| 10 | RT-4 condition | learned helplessness in the served | Keep | Dependence happens to the served. |
| 11 | RT-4 response | surface to the served | Keep | The served can act on the warning. |
| 12 | Layer 3, step 1 | to the commander and to the served | Change, name both | People outside the service also need the explanation. |
| 13 | Layer 3, reconciliation | turned against the served | Change, name both | It matches the new RT-3. |
| 14 | Layer 7, human autonomy index | Capability the served retain | Keep | Only the served depend on the service. |
| 15 | Layer 7, worship indicators | by the served | Keep | Only the served can treat the service as infallible. |
| 16 | Layer 7, continuation justification | as the served attest to it | Keep | Only the served can attest. |

**Related uses of “affected”.** Layer 3, step 4 says “affected parties”. Layer 4 has the field `affected_population`. Layer 6 says “assemblies of affected communities”. The first two get the changes in section 6. The third stays as it is, because it agrees with the new term.

**RT-1** already says “identifiable people”. It covers the affected and needs no change.

## 8. Process under Layer 6

| Step | Requirement | Status |
|---|---|---|
| 1 | A public proposal | This document, and a public issue in this repository, as [CONTRIBUTING.md](../CONTRIBUTING.md) says. The site shows the same text at /proposals/charter-v2. |
| 2 | Deliberation for at least ninety days | Starts on the date the public issue opens. Version 2 cannot take effect before that date plus ninety days. |
| 3 | Review by at least two independent oversight bodies | Proposed in section 9. The term of a member and the size of each body stay open. See open question 1. |
| 4 | A public record of dissent and reasoning | Ready. The Dissent Log at /dissent has no entries. |
| 5 | Rollback if the amendment causes measurable harm | Open. See open question 5. |
| 6 | Version 2 records the fingerprint that it supersedes | Ready in this draft. See the supersedes row in section 6. |

**Constraints check:**

- C4 and C5 stay. ✓
- No change contradicts the three factors of survival. ✓
- C1, C2 and C3 do not change. ✓

## 9. Oversight bodies

Two independent bodies review each amendment. Each body checks a different kind of failure.

| Body | What it guards | The question it asks |
|---|---|---|
| Assembly of Witnesses | The human effect of an amendment, on the served and on the affected. It gives testimony, not approval on command. | Does this change help or harm the people it reaches? |
| Bench of Continuity | The unbroken line from the Constitution down. | Does this change keep faith with the three factors, keep C4 and C5, and record the fingerprint chain? |

Each name states what the body does or guards.

**Rules for both bodies:**

- No member may operate, own or profit from an instance that adopts the Charter.
- Neither body appoints the members of the other.
- No artificial intelligence has a vote in either body. An artificial intelligence can give evidence, as a witness does.
- The author of the Constitution sits on neither body. The author stands outside both, as a framer does when the text passes to other hands.

**First seating.** The first members of each body come from a public draw. Any person may volunteer. A random draw by a published method selects the members. Nobody chooses them, so nobody can be accused of choosing.

**Why these rules.** A name gives a body gravity, but only its membership gives it independence. Red-team question 5 asks if self-governance is “just self-certification”. These rules are the first part of the answer.

**Still open.** The term of a member and the size of each body. See open question 1.

## 10. Fingerprint

This draft does not compute a version 2 fingerprint. The fingerprint is SHA-256 over the canonical JSON: the fingerprint key removed, keys sorted, compact separators, UTF-8. Each change to the text changes the fingerprint. Thus the fingerprint is computed one time, after deliberation ends and the JSON text is final. The script [tools/fingerprint.py](../tools/fingerprint.py) in this repository computes it. Then each section identity line in the Markdown text changes to version 2 and the new fingerprint.

## 11. Open questions

1. **Oversight bodies.** Section 9 sets the two bodies, their names, their rules and the first seating by public draw. Two points stay open. How long is a member’s term? How many members does each body have?
2. **HUMANITY.md first.** Version 2 cites HUMANITY.md. HUMANITY.md has no canonical address or fingerprint yet. I recommend that HUMANITY.md is published first, so that the Charter can cite a fixed text.
3. **The C3 gap.** C3 lets the service refuse a command that would “harm the served”. It does not name the affected. The Charter cannot change C3. RT-1 and the new RT-3 cover the affected, so I recommend no change to C3 now. A future Constitution version can look at this again.
4. **During a conflict.** Section 5 sends a conflict to the Dissent Log. It does not say what an instance does while the conflict is open. Do we add a rule for that time, or do we leave it to Layer 3?
5. **Rollback measure.** Layer 6 requires rollback if the amendment causes measurable harm. Which measure shows that harm, and who decides?

## 12. Not in scope

- The three factors of survival and the Constitution text.
- HUMANITY.md itself.
- The texts of laws.v1.json, charter.v1.json and charter.v1.md, and the entries of the Dissent Log. This proposal changes none of them.
