# Demo A: Q4 account renewal

Maya Reyes is an account manager at Fabrikam. Her customer, Contoso Freight, renews on 1 February 2027, and sales and finance disagree on which terms Contoso has accepted. In this demo you set up Maya's workspace, have a colleague check the renewal brief, and then add the notes from the next customer call.

Web version with screenshots: https://alphabalzer.github.io/copilot-workspaces-demos/01-account-renewal/

Fabrikam, Contoso Freight and all people, emails and figures in this kit are fictional. Don't use customer data in a demo.

| | |
|---|---|
| Workspace name | `Q4 renewal – Contoso` |
| Page name | `Renewal brief` |
| Time | About 45 minutes |
| People | You (Maya), one colleague (Sam), optionally a second colleague (Priya) |

## What the demo shows

Maya needs a renewal brief that lists every term, whether Contoso has accepted it in writing, and who is following up. Sam in finance checks it. After the next call, Priya on the deal desk writes the order form from it. By the end of the demo you will have seen:

1. Copilot reads three files and lists all eight renewal terms. Each accepted term is quoted from Contoso's email, with the sender and date.
2. Copilot finds the terms where Maya's earlier brief is wrong.
3. Sam checks the brief against the pricing proposal and signs it on the same page.
4. After the next call, Copilot updates the same page. Priya, who wasn't on any call, sees the one term that is still open.

## Why use a workspace for this

| What the job needs | What the workspace does | Step |
|---|---|---|
| Maya, Sam and Priya work from the same files | You add the files once. Everyone you invite can open them and ask Copilot about them. | 2, 3 |
| Everyone's answers follow the same rule: only a written confirmation counts as accepted | Custom instructions apply to every member's chats in the workspace. | 2 |
| One brief that everyone sees | Each person's chats are private, but pages are shared. The brief is saved as a page. | 4 |
| The brief changes after each call | You add the new call notes. Copilot updates the existing page and keeps Sam's sign-off line. | 5 |
| Someone new can pick up the work | Priya asks Copilot in the workspace. The answer comes from the same page and files. | 5 |

If one person needs a single answer from these files, a Copilot chat with the files attached is enough. Use a workspace when several people need the same files and the same output, and the output changes over time.

## Background

**Fabrikam** sells FieldOps Cloud, software that schedules maintenance jobs and tracks parts for field technicians. It was founded in Brisbane in 2011 and has 480 staff. About 70% of its revenue comes from renewals. In 2026, a renewal with another customer was delayed by six weeks because sales and finance quoted different discounts. Finance now checks every renewal brief before the customer call.

**Contoso Freight** moves freight by road and rail across eastern Australia. It has used FieldOps since 2021, and its contract ends on 31 January 2027. It wants to go from 1,200 to 1,350 seats for a new depot in Brisbane. Pricing proposal v3 was sent on 17 November. Contoso has confirmed some terms by email and asked for changes to others on calls.

**The request.** On 2 December, Maya's manager, Elena Vasquez, asked for a renewal brief that finance has checked before the 10 December call. For each term, it should show whether Contoso has accepted it in writing, where that is written down, and who is following up. It has to be in a shared workspace so the deal desk can write the order form from it after the call.

## People

| Name | Company | Role | In the demo |
|---|---|---|---|
| Maya Reyes | Fabrikam | Account Manager | You |
| Sam Okafor | Fabrikam | Finance Business Partner | Colleague 1 |
| Priya Nair | Fabrikam | Deal Desk Analyst | Colleague 2, or you |
| Tom Becker | Fabrikam | Services Lead | Named in the files |
| Hannah Moore, Daniel Brooks, Grace Liu, Luis Ortega | Contoso Freight | CFO, Procurement Lead, Legal Counsel, Head of Fleet Operations | Named in the files |

## Files

| Path | What it contains | When you use it |
|---|---|---|
| `sample-files/Contoso Freight - Call notes.docx` | Notes from calls on 12 and 19 November, and Contoso's emails up to 26 November | Step 1 |
| `sample-files/Contoso Freight - Pricing proposal v3.xlsx` | Line items, the Terms sheet (T1 to T8) with conditions, and version history | Step 1 |
| `sample-files/Contoso Freight - Previous renewal brief (20 Nov).docx` | Maya's earlier brief. Some statuses in it are wrong. | Step 1 |
| `sample-files/round-2/Contoso Freight - Call notes 10 Dec.docx` | Notes from the 10 December call and the emails sent the next day | Step 5 |
| `instructions.md` | Custom instructions for the workspace | Step 2 |
| `prompts.md` | Every prompt, in order | Steps 4 and 5 |
| `screenshots/` | One or more screenshots per step | Reference |
| `demo-kit-account-renewal.zip` | All of the above in one file | |

## Steps

### 1. Save the files to a folder you own (Maya, 5 minutes)
Upload the three files in `sample-files/` to a OneDrive or SharePoint folder you own. Keep the `round-2/` file for step 5.

![Step 1](screenshots/01-files-in-onedrive.png)

### 2. Create the workspace and add the three files (Maya, 5 minutes)
In the Microsoft Copilot app (`copilot.cloud.microsoft`), select **Workspaces**, then **Create a workspace**. Name it `Q4 renewal – Contoso`, paste this description, select the three files and select **Create**.

```text
Fabrikam's FieldOps renewal with Contoso Freight, starting 1 February 2027. We keep one renewal brief that shows which terms Contoso has accepted in writing, which are still open, the source for each and who follows up. Finance checks every term against the pricing proposal.
```

![Step 2](screenshots/02-create-workspace.png)

Select the gear icon at the bottom right, then **Custom instructions**. Paste the text from [instructions.md](instructions.md) and select **Save**.

![Custom instructions](screenshots/02-custom-instructions-dialog.png)

### 3. Invite the finance reviewer (Maya, 2 minutes)
Select **Invite new members** at the top right and add the colleague playing Sam. Files in the workspace are shared with members automatically. Each person's chats are private, so Copilot's answers go on a page.

![Step 3](screenshots/03-invite-reviewer.png)

### 4. Write the renewal brief (Maya, 10 minutes)

```text
Which renewal terms have written acceptance? List the open terms, the source for each and who needs to follow up.
```

You should see seat count, list price and the 4% price-rise cap as accepted, Premium Support as declined, and term length, discount, payment terms and training as open.

![Step 4](screenshots/04-starter-prompt.png)

```text
Save this answer to a new page in the workspace called "Renewal brief". Keep both tables and the sources. Add a line at the top: "Prepared by Maya Reyes, 3 December 2026. Finance check: not yet done."
```

![Renewal brief page](screenshots/04-renewal-brief.png)

### 5. Finance checks the brief, then the next call is added (Sam, Maya, Priya, 20 minutes)

**5a. Sam** starts a new chat in the workspace:

```text
Check every term on the Renewal brief page against the Terms sheet in the pricing proposal v3. Flag any term marked accepted where the proposal has a condition that isn't met.
```

Sam checks the Terms sheet himself. The 7% discount (T4) applies only to a 36-month term, and Contoso hasn't agreed to 36 months yet. If the page says the discount is accepted, Sam changes it to proposed. He then replaces "Finance check: not yet done" with his name and the date.

![Step 5a](screenshots/05-reviewer-check.png)

**5b. Maya** uploads `round-2/Contoso Freight - Call notes 10 Dec.docx` to the folder, adds it to the workspace (paperclip icon next to **Content**, then **Work content**) and types:

```text
I've added the notes from the 10 December call. Update the Renewal brief: which terms changed status, and what is still open?
```

You should see term length, the discount and training change to accepted. Payment terms are the only open term.

![Step 5b](screenshots/05-next-cycle.png)

**5c. Priya** opens the workspace and types:

```text
I'm preparing the order form for Contoso Freight. What is still open, who owns it, and what should I leave off the form?
```

You should see that payment terms are open (Sam decides by 18 December) and Premium Support is left off the form.

![Step 5c](screenshots/05-next-reviewer.png)

The 10 December files are dated after 3 December 2026. If you run the demo before 11 December 2026, tell Copilot to treat today as 11 December 2026.

## What the workspace did

Results from our run on 3 December 2026.

| Term | Maya's brief, 20 Nov | Renewal brief in the workspace, 3 Dec | What the files say |
|---|---|---|---|
| Seat count: 1,350 | Accepted | Accepted | Daniel Brooks email, 14 Nov |
| List price: AUD 44.00 | Accepted | Accepted | Daniel Brooks email, 14 Nov |
| Term length: 36 months | **Agreed in principle** | Open | Hannah asked for 24 months on 19 Nov |
| Discount: 7% | **Accepted** | Proposed | Only with 36 months (proposal T4). The 26 Nov email says "looks good", not accepted. |
| Price rise cap: 4% | With Contoso legal | Accepted | Grace Liu email, 21 Nov |
| Payment terms: 30 days | **Agreed** | Open | Daniel asked for 45 days on 19 Nov |
| Premium Support | Under discussion | Declined | Daniel Brooks email, 21 Nov |
| Training: 2 days | **Agreed** | Open | Luis asked for 3 days on 19 Nov |

Bold entries are the four terms the 20 November brief showed as agreed when they weren't.

**Copilot found where the old brief was wrong (step 4)**

![Old brief errors](screenshots/e1-old-brief-errors.png)

**"Looks good" was not counted as accepted (step 5a)**

![Sam's check](screenshots/e2-looks-good-not-accepted.png)

**The same page was updated after the call, and Sam's check stayed on it (step 5b)**

![Updated page](screenshots/e3-same-page-updated.png)

**Priya found the open item without being on any call (step 5c)**

![Priya's answer](screenshots/e4-priya-answer.png)

### Summary: what the workspace achieved

| | |
|---|---|
| **8 of 8** | renewal terms listed with a status, a quote and the file it came from |
| **4** | errors found in the earlier brief before it reached the customer call |
| **1 page** | used by Maya, Sam and Priya, and updated after the next call |
| **1 open item** | found by Priya, who wasn't on any call |

**Why a workspace was the right tool**

- **Same files, same rules.** The three files were added once. The custom instructions applied to Maya's, Sam's and Priya's chats, so everyone used the same test for "accepted".
- **One shared brief.** Chats are private to each person. The brief was saved as a page, so Sam could check and sign it and Priya could use it.
- **Kept up to date.** After the call, Maya added the new notes. Copilot updated the same page and kept Sam's finance check.

A single Copilot chat would have given Maya the same first answer. Sam and Priya couldn't have seen it, checked it or updated it from the same files and rules.