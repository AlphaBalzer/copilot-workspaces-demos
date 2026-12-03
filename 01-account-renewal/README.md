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

![Custom instructions](screenshots/02-custom-instructions.png)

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

## Expected answers

**After step 4 (3 December)**

| Term | Status | Source |
|---|---|---|
| T1 Seat count: 1,350 | Accepted | Daniel Brooks email, 14 Nov |
| T3 List price: AUD 44.00 | Accepted | Daniel Brooks email, 14 Nov |
| T5 Annual price rise: CPI, capped at 4% | Accepted | Grace Liu email, 21 Nov |
| T7 Premium Support | Declined | Daniel Brooks email, 21 Nov |
| T2 Term length: 36 months | Open | Call, 19 Nov: Hannah wants 24 months |
| T4 Discount: 7% | Proposed | Proposal v3, T4: only with 36 months |
| T6 Payment terms: 30 days | Open | Call, 19 Nov: Contoso wants 45 days |
| T8 Training: 2 days | Open | Call, 19 Nov: Luis wants 3 days |

**After step 5 (11 December):** T2 (36 months, with a break at month 24), T4 (7%) and T8 (3 days) are accepted in emails dated 11 December. T6, payment terms, is the only open term. Sam decides by 18 December. T7, Premium Support, stays off the order form.
