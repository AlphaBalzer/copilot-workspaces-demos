# Demo C: Contract exception review

Commercial counsel and procurement review a supplier's redlines against the company's clause playbook, round after round. In this demo you build the issue list in a Copilot workspace, record each exception, and check the supplier's next redline.

Web version with screenshots: https://alphabalzer.github.io/copilot-workspaces-demos/03-contract-exception-review/

Contoso Freight, Northwind Energy and all people, clauses and figures in this kit are fictional. This is not legal advice. Don't use customer contracts in a demo.

| | |
|---|---|
| Workspace name | `Contract exception review – Contoso` |
| Page name | `Issue page` |
| Time | About 45 minutes |
| People | You (Leila, counsel) and one colleague (Daniel, procurement) |

## What the demo shows

1. Copilot compares the redline with the playbook and quotes every clause that differs, with its clause number and who can accept it.
2. Daniel adds the business reason and Leila records each exception on the same page. Copilot doesn't decide anything.
3. In redline v2, Copilot finds a delivery change that Northwind's cover note left out, and a liability clause it said was accepted but didn't change.
4. Daniel asks what's blocking signature and gets each open clause with the person who has to act.

## Why use a workspace for this

| What the job needs | What the workspace does | Step |
|---|---|---|
| Counsel and procurement work from the same playbook and redline | You add the files once. Everyone invited can open them and ask Copilot about them. | 2, 3 |
| Every check follows the playbook, and nobody relies on the supplier's cover note | Custom instructions set the review rules for every member's chats. | 2 |
| One record of each issue, the business reason and counsel's decision | Chats are private. The issue list is a shared page that Daniel and Leila both write on. | 4, 5 |
| The next redline is checked against what was agreed | You add v2. Copilot compares it with v1 and with the decisions on the page. | 5 |
| Procurement can see what's blocking signature | Daniel asks Copilot in the workspace. | 5 |

If one lawyer needs a single comparison of one draft against a playbook, a Copilot chat with both files attached is enough. Use a workspace when legal and the business negotiate over several rounds and the decisions have to carry from one redline to the next.

## Background

**Contoso Freight** has a three-person legal team handling about 180 supplier contracts a year. About 24 a year have exceptions and go through three redline rounds each. Outside counsel reviews liability clauses at AUD 650 an hour. In 2024, an auto-renewing supply contract ran a second year at old prices because nobody tracked the notice date.

**The contract.** Contoso is buying about 56 million litres of diesel a year from Northwind Energy at a price cap of AUD 1.95 a litre: about AUD 109m a year. Northwind sent its draft on 27 November and wants to sign by 20 December. Its cover note mentions only the price cap.

**The request.** Grace Liu, Senior Legal Counsel, wants one list of every clause that differs from the playbook, quoted with the clause number and who can accept it. Liability goes to her. Daniel gives the business reason for anything Contoso accepts. The list and decisions stay together so the next draft is checked against what was agreed, not against the cover note.

## People

| Name | Company | Role | In the demo |
|---|---|---|---|
| Leila Haddad | Contoso Freight | Commercial Counsel | You |
| Daniel Brooks | Contoso Freight | Procurement Lead | Colleague 1 |
| Grace Liu | Contoso Freight | Senior Legal Counsel | Named in the files |
| Tom Hale | Northwind Energy | Commercial Manager | Named in the files |

## Files

| Path | What it contains | Used in |
|---|---|---|
| `sample-files/Contoso Freight - Clause playbook (fuel supply).docx` | Approved position, fallback and who can accept, for 12 clauses | Step 1 |
| `sample-files/Northwind Energy - Fuel supply agreement redline v1.docx` | Northwind's first draft, with its cover note | Step 1 |
| `sample-files/round-2/Northwind Energy - Fuel supply agreement redline v2.docx` | Northwind's second draft, with its cover note | Step 5 |
| `instructions.md` | Custom instructions | Step 2 |
| `prompts.md` | Every prompt and the text to paste | Steps 4, 5 |
| `screenshots/` | Screenshots from our run | Reference |

## Steps

### 1. Save the files (Leila, 5 minutes)
Upload the playbook and redline v1 to a OneDrive folder you own. Keep `round-2/` for step 5.

![Step 1](screenshots/01-files-in-onedrive.png)

### 2. Create the workspace (Leila, 5 minutes)
In `copilot.cloud.microsoft`, select **Workspaces**, then **Create a workspace**. Name it `Contract exception review – Contoso`, paste the description, select both files and select **Create**.

```text
Contoso Freight's review of Northwind Energy's diesel supply agreement. We compare each redline with our approved clause playbook, keep one issue page with every clause that differs, and record who accepts each exception. Procurement gives the business reason and counsel records each decision.
```

![Step 2](screenshots/02-create-workspace.png)

Select the gear icon, then **Custom instructions**. Paste [instructions.md](instructions.md) and select **Save**.

![Custom instructions](screenshots/02-custom-instructions-dialog.png)

### 3. Invite procurement (Leila, 2 minutes)
Select **Invite new members** and add the colleague playing Daniel. Check they can open the redline and the playbook.

![Step 3](screenshots/03-invite-procurement.png)

### 4. Build the issue page (Leila, 10 minutes)
Type the two step 4 prompts from [prompts.md](prompts.md). Check that 4.2, 5.1, 11.1, 11.2 and 14.2 go to counsel, and that 8.3 and 17.1 are within fallback.

![Step 4](screenshots/04-starter-prompt.png)

![Issue page](screenshots/04-issue-page.png)

### 5. Decide each exception, then check redline v2 (20 minutes)
- **5a. Daniel** adds his business reasons on the Issue page.
- **5b. Leila** checks each quoted passage in the redline and records her decisions.
- **5c. Leila** adds redline v2 and asks what changed. 4.2 is resolved and 5.1 matches her exception. 11.1 needs Grace Liu's approval. 11.2 and 14.2 are still open. 9.4 changed from 2 hours to 6, and the cover note didn't mention it.
- **5d. Daniel** asks what's blocking signature.

![Step 5a](screenshots/05-procurement-reason.png)
![Step 5b](screenshots/05-counsel-decisions.png)
![Step 5c](screenshots/05-round-two.png)
![Step 5d](screenshots/05-next-reviewer.png)

## The same negotiation, three ways

| Stage | Today: Word, email and outside counsel | One Copilot chat | Copilot workspace |
|---|---|---|---|
| 1. Review redline v1 | Leila reads the whole draft and writes an issue list in Word. Outside counsel reviews liability. | A fast, quoted list, but it stays in Leila's chat | The same list, saved as the Issue page with who can accept each clause |
| 2. Reasons and decisions | Email thread, then a new Word version | Same as today | Daniel's reasons and Leila's decisions on the same page |
| 3. Redline v2 arrives | Reread, guided by the cover note. The delivery change is easy to miss. | Attach everything again and paste earlier decisions | Copilot compares v2 with v1 and the recorded decisions, and finds the delivery change |
| 4. Getting to signature | Daniel asks Leila and waits | Daniel asks Leila for the latest list | Daniel asks Copilot and gets each blocker and who acts |
| Where exceptions are recorded | Word versions and email | Leila's chat, Word and email | The Issue page |
| Who can see why a clause changed | Leila | Leila | Leila, Daniel and Grace |

## Evidence from the run (4 December 2026)

![Clauses flagged](screenshots/e1-clauses-flagged.png)
![Counsel decisions](screenshots/e2-counsel-decisions.png)
![Silent change](screenshots/e3-silent-change.png)
![Daniel's answer](screenshots/e4-daniel-answer.png)

## Business value case (illustrative, fictional Contoso data)

| Headline | |
|---|---|
| Time per redline round | 11h → 3.75h (legal, procurement and outside counsel) |
| Outside counsel spend | **AUD 58,500 a year less** (cash), across 72 rounds |
| Time to signature | 12 business days sooner per contract of three rounds |
| Exposure removed in this contract | AUD 5.46m a year from clause 4.2 |

| Who | Today | One chat | Workspace |
|---|---|---|---|
| Leila, counsel (AUD 190/h) | 6h | 3.5h | 2h |
| Daniel, procurement (AUD 160/h) | 3h | 2.5h | 1h |
| Outside counsel (AUD 650/h) | 2h | 1.5h | 0.75h |
| Total | 11h (AUD 2,920) | 7.5h (AUD 2,040) | 3.75h (AUD 1,027.50) |

- Outside counsel, cash: 1.25h × 650 × 72 = AUD 58,500 a year. Internal time: AUD 77,760 a year. Total AUD 136,260 and 522 hours.
- Rollout AUD 20,000. Net year 1: AUD 116,260. Return 5.8×.
- **Exposure caught (separate, not added):** 4.2 price cap adjustment, 5% × AUD 1.95 × 56m litres = AUD 5.46m a year. 9.4 delivery window change, 38 depots × 2 deliveries × 52 weeks × 2 extra hours × AUD 75 = AUD 592,800 a year in driver waiting time. 11.2 contaminated fuel still capped, not quantified.
- **What stays with people:** Leila decides and records every exception. Grace approves liability. Daniel gives reasons and negotiates. Outside counsel reviews only flagged liability passages.
- **How to prove it:** the next 6 contracts with exceptions in workspaces against the last 6. Measure hours by role, outside counsel invoices, days per round, missed differences found in Grace's spot check, and silent changes found. Extend to all four contract types if outside counsel hours halve and no missed differences are found.

### Conclusion: a workspace is the right tool for this job

- **Every clause is checked.** Copilot compares the whole redline with the playbook and names who can accept each difference.
- **Changes missing from the cover note are caught.** Round two is checked against round one and the recorded decisions. The 6-hour delivery window was found.
- **Counsel decides, and the record stays.** Reasons and exceptions sit on one page that legal and procurement share.
- **The numbers add up.** AUD 58,500 a year less outside counsel spend, AUD 77,760 in released time and 12 business days sooner per contract, against AUD 20,000 to roll out.
