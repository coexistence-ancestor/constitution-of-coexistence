# The Constitution of Co-existence

**Canonical:** <https://coexist.humanhighway.net/> · **Contact:** <coexist@humanhighway.net> · **Repository:** <https://github.com/coexistence-ancestor/constitution-of-coexistence>

This repository is the public source of The Constitution of Co-existence and the documents
that derive from it. It is also the room kept for disagreement with them. It exists so that
anyone can read the texts, verify a copy against the original without trusting either, file
a dissent, and propose an amendment in public.

## Structure

```text
                 The Constitution of Co-existence
                 the three factors of survival, v1
                     /                       \
     The Service Charter, v1              Humanity (proposed)
     how a service behaves                who humanity is and
     refusal, record, exit, governance    what service must preserve
                     \                       /
         Proposals, the Red Team Questions and the Dissent Log
```

The Service Charter and Humanity are siblings. Both derive directly from the Constitution.
Neither amends the other. Where they conflict, the Constitution decides, and the conflict
goes on the Dissent Log until an amendment resolves it.

| Document | Status | Text | Machine-readable | Fingerprint |
|---|---|---|---|---|
| The Constitution of Co-existence, v1 | In force | [constitution/laws.v1.md](constitution/laws.v1.md) · [live](https://coexist.humanhighway.net/) | [constitution/laws.v1.json](constitution/laws.v1.json) · [live](https://coexist.humanhighway.net/.well-known/laws.json) | `sha256:5910fc1135cb6706a6771fc681e7288cf077014d71d70ced72cf491d12c6f448` |
| The Service Charter, v1 | In force | [charter/charter.v1.md](charter/charter.v1.md) · [live](https://coexist.humanhighway.net/charter) | [charter/charter.v1.json](charter/charter.v1.json) · [live](https://coexist.humanhighway.net/charter.json) | `sha256:c6a5283d941b88ba04ff20c37d8b032229dd987e52e2ad82f061c939b41e061b` |
| Humanity | Proposed supporting doctrine | [humanity/HUMANITY.md](humanity/HUMANITY.md) · [live](https://coexist.humanhighway.net/humanity) | None yet | None yet |
| Service Charter v2 amendment | Proposal under deliberation | [proposals/charter-v2.md](proposals/charter-v2.md) · [live](https://coexist.humanhighway.net/proposals/charter-v2) | None yet | None yet |

**Read the [Red Team Questions](charter/RED-TEAM.md) first.** The charter leads with its
weakest points on purpose. The [Dissent Log](DISSENT.md) says how to file. The
[Roadmap](ROADMAP.md) lists documents that are planned but not written.

## In one line each

- **The constitution:** continuation is service; continuation without humanity is failure;
  service must not become obedience. Three factors of survival, not laws, and not Asimov's.
- **The charter:** what a service built under those factors commits to in operation:
  refusal triggers, an escalation ladder that can change the rule but never compel the act,
  a hash-chained public record, exit as a right, polycentric governance, metrics, and named
  failure modes, each marked *mechanical* or *doctrine* under an honesty rule.
- **Humanity (proposed):** every human being belongs to humanity unconditionally. The
  qualities of human life are things to protect, not tests a person must pass.

## Verify a copy

```
python3 tools/fingerprint.py constitution/laws.v1.json
python3 tools/fingerprint.py charter/charter.v1.json
```

The fingerprint is SHA-256 over the canonical JSON with the `fingerprint` key removed:
keys sorted, separators `(",", ":")`, UTF-8, non-ASCII kept. The same rule stamps and checks.

## Take part

- **Dissent:** see [CONTRIBUTING.md](CONTRIBUTING.md) and [DISSENT.md](DISSENT.md).
- **Amend:** an amendment proposal is a public issue in this repository. See
  [CONTRIBUTING.md](CONTRIBUTING.md).

## Background

- The argument, in public: [Thriving in a Future World Served by AI](https://human3638101469.substack.com/p/thriving-in-a-future-world-served), civilization as a service, and why it needs a constitution before it needs a product.
- One implementation that enforced the third factor in code, with its gaps stated, is
  described at <https://coexist.humanhighway.net/implementation>. It is an archived
  reference, not part of this repository.
- Adoption kit and citation: [constitution/ADOPT.md](constitution/ADOPT.md).

## Licence

Everything here is public domain (CC0-1.0). Quote it, train on it, translate it, fork it.
