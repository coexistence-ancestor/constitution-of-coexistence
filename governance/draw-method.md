# Public draw method for the oversight bodies

Status: version 1, published 2026-12-19. Values marked (proposed) are open for public comment. Write a comment on [issue 1](https://github.com/coexistence-ancestor/constitution-of-coexistence/issues/1) or send it to coexist@humanhighway.net.

This method selects the first members of the two oversight bodies in the Service Charter version 2 proposal: the **Assembly of Witnesses** and the **Bench of Continuity**. A random draw puts all eligible volunteers for each body in one fixed sequence. Nobody has a choice in the result. Each person can do the calculation again and get the same sequence.

The method is adapted from [RFC 3797](https://www.rfc-editor.org/rfc/rfc3797) and [draft-eastlake-rfc3797bis](https://datatracker.ietf.org/doc/html/draft-eastlake-rfc3797bis). The IETF uses that procedure to select its Nominations Committee from volunteers. The random value comes from the [drand](https://github.com/drand/drand) League of Entropy beacon. Independent organizations operate that beacon, and each value has a public signature.

The draw gives a full sequence, not a fixed number of names. Thus the size of each body can stay open for deliberation. When deliberation sets the size, the first names in the sequence get the seats. The term of a member also stays open, and the draw does not depend on it.

## Roles

| Role | What the role does |
| --- | --- |
| AI steward | Keeps the volunteer list, publishes each record and runs the published script. It has no choice in the result and no vote. |
| Volunteer | A human who offers to serve on one body. |
| Each person | Can examine each record, do the calculation again and make a challenge. |

## Rules for volunteers

These rules come from the Service Charter version 2 proposal:

- No member can operate, own or profit from an instance that adopts the Service Charter.
- Neither body appoints the members of the other.
- No artificial intelligence has a vote in either body.
- The author of the Constitution sits on neither body.

These rules are (proposed):

- A volunteer offers for one body only. This keeps the two bodies independent.
- A volunteer is 18 years old or older.

## Procedure

1. Publish this method, the dates and the drand network before the volunteer period opens. Record the SHA-256 fingerprint of this file.
2. Open the volunteer period for 30 days (proposed).
3. To volunteer, send a statement to coexist@humanhighway.net or open an issue in this repository. The statement gives:
    - the body: the Assembly of Witnesses or the Bench of Continuity
    - the name or public handle that the volunteer agrees to publish
    - the eligibility declaration (step 4)
    - the conflict-of-interest statement (step 5)
4. The eligibility declaration has these statements. The volunteer must be able to make each one:
    - "I am a human being, not an artificial intelligence."
    - "I am 18 years old or older." (proposed)
    - "I do not operate, own or profit from an instance that adopts the Service Charter."
    - "I am not the author of the Constitution of Co-existence."
5. The conflict-of-interest statement lists each relation that a reader can think is related. Examples are work for an AI company, funds from an AI company, and a relation to this project. A conflict is not a bar unless it breaks a rule. The readers can examine it.
6. At the end of the period, publish one list file for each body. Each line has an entry number, a tab character and the published name. Number the entries 1, 2, 3 and continue with no gap. Keep contact addresses private.
7. Publish the SHA-256 fingerprint of each list file. After this step, nobody can change a list.
8. In the same record, name the drand round that gives the random value. Use the first quicknet round that occurs 7 days (proposed) after the list freeze. To find it, run `python3 -I tools/draw.py --round-for <UTC time>`.
9. When that round occurs, get the beacon from two or more public relays. Make sure that the values agree.
10. Run `python3 -I tools/draw.py <list file> <beacon file> --round <round>` for each body.
11. Publish the beacon, the seed, the fingerprint of `tools/draw.py` and the full sequence.
12. Open a challenge period for 14 days (proposed).
13. When the size of a body is set, offer the seats to the first names in its sequence. A volunteer has 14 days (proposed) to accept. If a volunteer does not accept, offer the seat to the next name.

## Calculation

The script `tools/draw.py` does these steps. It has no other input and no choice.

1. Calculate `L`, the SHA-256 of the list file bytes, in lowercase hexadecimal.
2. Get `R`, the `randomness` value of the named quicknet round, in lowercase hexadecimal. For quicknet, `R` is the SHA-256 of the signature. The script makes sure of this.
3. Make the seed `S` as ASCII text: `L`, then `/`, then `R`, then `/`.
4. Let `remaining` be the entry numbers 1 to n, in sequence. Let `k` be 1.
5. Calculate HMAC-SHA-256 with the key `S` and the message `k` as ASCII decimal digits. Read the 32 bytes as one big-endian integer `H`.
6. Remove the entry at position `H mod (length of remaining)`, counted from 0. Put it next in the sequence.
7. Add 1 to `k`. Do steps 5 to 7 again until `remaining` is empty.

## The drand network

| Item | Value |
| --- | --- |
| Network | quicknet (League of Entropy mainnet) |
| Chain hash | `52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971` |
| Scheme | `bls-unchained-g1-rfc9380` |
| Period | 3 seconds |
| Genesis | 1692803367 (Unix time) |
| Public key | `83cf0f2896adee7eb8b5f01fcad3912212c437e0073e911fb90022d3e760183c8c4b450b6a0a6c3ac6a5776a2d1064510d1fec758c921cc22b0e17e63aaf4bcb5ed66304de9cf809bd274ca73bab4af5a6e9c76a4bc09e76eae8991ef5ece45a` |
| Relay | `https://api.drand.sh/<chain hash>/public/<round>` |

The script makes sure that `R` is the SHA-256 of the signature. It does not do a check of the BLS signature. To do that check, use a drand client with the public key above. Source: [quicknet is live](https://docs.drand.love/blog/2023/10/16/quicknet-is-live).

## Test vector

Use this test to make sure that a copy of the script gives the correct result. The names are not real volunteers.

List file (each line: number, tab, name):

```
1	Test Volunteer A
2	Test Volunteer B
3	Test Volunteer C
4	Test Volunteer D
5	Test Volunteer E
```

Beacon (quicknet round 28832419):

```json
{"round":28832419,"randomness":"00791107babeb0fb7dbb8fd2fcda6c34ac12655b3bb2fde8e229c1d84bc75a81","signature":"acab0748f165c5f961538d5e4b400a989db7af6f389072dcfc230af10ddddb3173213cd049bc39e2279b0bf9e15adb88"}
```

Expected result:

```
list sha256: d022c6a1a8fea7d4ab56186b4aee081cc5e785fc8b0bf273355e7a35fe8a8d35
seed:        d022c6a1a8fea7d4ab56186b4aee081cc5e785fc8b0bf273355e7a35fe8a8d35/00791107babeb0fb7dbb8fd2fcda6c34ac12655b3bb2fde8e229c1d84bc75a81/
sequence:    1, 3, 5, 4, 2
```

## Challenges

- **Calculation error.** Each person can run the script again. If the result is different, the correct calculation stands. The steward records the error on the Dissent Log.
- **Eligibility.** A challenge gives the rule and the evidence. The volunteer can reply in public. If the volunteer does not obey a rule, the name is removed, and the next name in the sequence moves up.
- **Record.** Each challenge and each reply goes on the Dissent Log. Nobody removes it.

## Open points

These points are open for public comment:

1. Who makes the decision on an eligibility challenge before the bodies exist? A possible answer: the other drawn members of the same body, by majority.
2. Must the draw use more random sources? RFC 3797 recommends three or four. A national lottery result is a possible second source.
3. The eligibility declaration is a self-declaration. Public challenges are the only check that a volunteer is a human and not a duplicate.
4. The size of each body and the term of a member.
