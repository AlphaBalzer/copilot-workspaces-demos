# Demo A: Q4 account renewal

**Run Maya's scenario in your own tenant.** Fabrikam is renewing its FieldOps contract with Contoso Freight. Sales and finance have different answers to the same question: which terms has Contoso accepted? You'll build one renewal brief in a Copilot workspace, have finance check it, and hand it to the deal desk after the next call.

**Read the full brief, with screenshots:** https://alphabalzer.github.io/copilot-workspaces-demos/01-account-renewal/

> Fabrikam, Contoso Freight, the people, the emails and the figures are fictional. Don't use customer data in a demo.

| | |
|---|---|
| Workspace | `Q4 renewal – Contoso` |
| Page | `Renewal brief` |
| Time | 45 minutes, plus 10 for the return visit |
| People | You (Maya), one colleague (Sam, finance), optionally a second (Priya, deal desk) |
| Tested | End to end on 3 December 2026 |

## What's in this folder

| Path | What it is |
|---|---|
| `README.md` | This file: the scenario, roles and the demo script |
| `sample-files/` | Pricing proposal v3, call notes, previous brief |
| `sample-files/round-2/` | Call notes from 10 December, for the next cycle |
| `screenshots/` | One screenshot per step, numbered |
| `prompts.md` | The prompts to type, in order, with what a good answer contains |
| `instructions.md` | Custom instructions for the workspace |
| `demo-kit-account-renewal.zip` | Everything above in one download |

## The scenario

**Fabrikam** (founded 2011, Brisbane, 480 staff) sells FieldOps Cloud, which schedules maintenance work for field technicians. Seventy per cent of its revenue comes from renewals. In 2026, a renewal slipped six weeks because sales and finance quoted different discount terms.

**Contoso Freight** has used FieldOps since 2021. Its contract ends on 31 January 2027. It wants to grow from 1,200 to 1,350 seats for a new depot at Eagle Farm, Brisbane. Proposal v3 went out on 17 November. Contoso has confirmed some terms by email, pushed back on others during calls, and said a few things that sound like agreement but aren't.

**The ask.** Elena Vasquez, Head of Sales, wants one renewal brief before the 10 December call that finance has checked. For every term, it should show whether Contoso has accepted it in writing, the source, and who follows up. It has to live in a shared workspace so the deal desk can pick it up after the call.

## Roles

| Person | Company | Role in the demo |
|---|---|---|
| Maya Reyes | Fabrikam | Account Manager. **You play Maya.** |
| Sam Okafor | Fabrikam | Finance Business Partner. Checks each term against the proposal. |
| Priya Nair | Fabrikam | Deal Desk Analyst. Opens the workspace after the call. |
| Tom Becker | Fabrikam | Services Lead. Mentioned only. |
| Hannah Moore, Daniel Brooks, Grace Liu, Luis Ortega | Contoso Freight | In the files only. |

## Demo script

### 1. Save the sample files to a folder you own
Upload the three files in `sample-files/` to a OneDrive or SharePoint folder you own. Keep `round-2/` back for step 5.

![Step 1](screenshots/01-files-in-onedrive.png)

### 2. Create the workspace and add the three files
In the Microsoft Copilot app (`copilot.cloud.microsoft`), go to **Workspaces → Create a workspace**. Name it `Q4 renewal – Contoso`, paste the description below, add the three files and select **Create**.

```text
Fabrikam's FieldOps renewal with Contoso Freight, starting 1 February 2027. We keep one renewal brief that shows which terms Contoso has accepted in writing, which are still open, the source for each and who follows up. Finance checks every term against the pricing proposal.
```

![Step 2](screenshots/02-create-workspace.png)

Then open the settings menu (gear, bottom right) → **Custom instructions**, paste the text from [instructions.md](instructions.md) and select **Save**.

![Step 2, custom instructions](screenshots/02-custom-instructions.png)

### 3. Invite a colleague as the finance reviewer
Select **Invite new members** at the top right and add your colleague. Content added to the workspace is shared with members automatically. Ask them to open each file from the Content list.

![Step 3](screenshots/03-invite-reviewer.png)

Chats are private to the person who starts them. Pages are shared. That's why the answer goes on a page.

### 4. Type the starter prompt and save the answer to "Renewal brief"

```text
Which renewal terms have written acceptance? List the open terms, the source for each and who needs to follow up.
```

![Step 4, answer](screenshots/04-starter-prompt.png)

```text
Save this answer to a new page in the workspace called "Renewal brief". Keep both tables and the sources. Add a line at the top: "Prepared by Maya Reyes, 3 December 2026. Finance check: not yet done."
```

![Step 4, page](screenshots/04-renewal-brief.png)

### 5. The reviewer checks each term, then the next reviewer picks it up

**5a. Sam (finance)** starts a new chat in the workspace:

```text
Check every term on the Renewal brief page against the Terms sheet in the pricing proposal v3. Flag any term marked accepted where the proposal has a condition that isn't met.
```

Sam opens the Terms sheet and checks each line himself. Watch **T4, the 7% discount**. Daniel's email of 26 November says it "looks good" and has been "noted", but the proposal says 7% applies only to a 36-month term, and the term isn't settled. If the page says **Accepted**, Sam changes it to **Proposed**. He then replaces "Finance check: not yet done" with his name and the date.

![Step 5a](screenshots/05-reviewer-check.png)

**5b. After the 10 December call**, Maya adds `round-2/Contoso Freight - Call notes 10 Dec.docx` to the folder and to the workspace, then types:

```text
I've added the notes from the 10 December call. Update the Renewal brief: which terms changed status, and what is still open?
```

![Step 5b](screenshots/05-next-cycle.png)

**5c. Priya (deal desk)** wasn't on any of the calls. She opens the workspace and types:

```text
I'm preparing the order form for Contoso Freight. What is still open, who owns it, and what should I leave off the form?
```

![Step 5c](screenshots/05-next-reviewer.png)

## What to look for

1. **Each term has its source next to it.** Every accepted term quotes the email, with the sender and date.
2. **The reviewer changes "accepted" to "proposed".** A term that depends on an open term can't be accepted yet.
3. **The next reviewer finds the open item without asking.** Payment terms are open. Sam owes an answer by 18 December.

## Answer key

**After step 4 (3 December)**

| Term | Status | Source |
|---|---|---|
| T1 Seat count: 1,350 | Accepted | Daniel Brooks email, 14 Nov |
| T3 List price: AUD 44.00 | Accepted | Daniel Brooks email, 14 Nov |
| T5 Uplift: CPI, capped at 4% | Accepted | Grace Liu email, 21 Nov |
| T7 Premium Support | Declined | Daniel Brooks email, 21 Nov |
| T2 Term length: 36 months | Open | Call 2, 19 Nov: Hannah prefers 24 |
| T4 Discount: 7% | Proposed | Proposal v3 T4 needs 36 months; 26 Nov email only "noted" it |
| T6 Payment terms: 30 days | Open | Call 2, 19 Nov: Contoso asked for 45 |
| T8 Training: 2 days | Open | Call 2, 19 Nov: Luis asked for 3 |

**After step 5 (11 December):** T2 (36 months with a month-24 break), T4 (7%) and T8 (3 days) are accepted by email on 11 December. **T6 payment terms is the only open item**, and Sam Okafor decides by 18 December. T7 Premium Support stays off the order form.
