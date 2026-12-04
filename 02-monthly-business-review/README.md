# Demo B: Monthly business review

A business operations lead, a financial controller and a CEO run the same monthly review every month. In this demo you build the review agenda in a Copilot workspace, have the numbers checked, record the decisions, and carry them into the next month.

Web version with screenshots: https://alphabalzer.github.io/copilot-workspaces-demos/02-monthly-business-review/

Contoso Freight and all people, decisions and figures in this kit are fictional. Don't use customer data in a demo.

| | |
|---|---|
| Workspace name | `Monthly business review – Contoso` |
| Page name | `Review agenda` |
| Time | About 50 minutes |
| People | You (Theo), one colleague (Raj, finance), one colleague (Andrea, chair) |

## What the demo shows

1. Copilot carries forward every open decision from last month, with its owner and due date, and marks the overdue one.
2. Copilot finds the AUD 900k overtime overrun that no leader has taken ownership of.
3. Raj's check finds that a AUD 400k maintenance "saving" is really deferred work, before it reaches the meeting.
4. Next month, Copilot updates the same page from the chair's decisions and shows which owner hasn't reported back.

## Why use a workspace for this

| What the job needs | What the workspace does | Step |
|---|---|---|
| Theo, Raj and Andrea work from the same pack and commentary | You add the month's files once. Everyone invited can open them and ask Copilot about them. | 2, 3 |
| The same rules every month | Custom instructions apply to every member's chats, every month. | 2 |
| One agenda and one decision record | Chats are private. The agenda is a shared page, and the chair writes decisions on it. | 4, 5 |
| Decisions carry into next month | Theo adds next month's files. Copilot updates the same page and checks each decision against the new commentary. | 5 |
| Every leader can see what they owe | Any member can ask Copilot what they owe the next review. | 5 |

If one person needs a one-off summary of a finance pack, a Copilot chat with the file attached is enough. Use a workspace when the same group meets every month and decisions have to carry from one meeting to the next.

## Background

**Contoso Freight** moves freight by road and rail across eastern Australia: about AUD 600m revenue a year, 38 depots, and a 39th at Eagle Farm opening on 1 March 2027. Nine leaders attend a monthly business review chaired by the CEO, Andrea Costa. November EBITDA was AUD 7.3m against a budget of AUD 10.0m. Overtime has been over budget for two months, and Fleet Operations and People & Safety each say it belongs to the other.

**The request.** Andrea wants the 9 December agenda to start with last month's decisions and who still owes an update. Every adverse variance over AUD 250k needs a named owner. Raj checks every number, and the agenda and decisions stay in one place so January starts where December finished.

## People

| Name | Role | In the demo |
|---|---|---|
| Theo Marsh | Business Operations Lead | You |
| Raj Patel | Financial Controller | Colleague 1 |
| Andrea Costa | Chief Executive Officer, chair | Colleague 2 |
| Ben Clarke | Head of People & Safety | Colleague 2, or you, in step 5d |
| Luis Ortega, Hannah Moore, Daniel Brooks, Mei Tanaka | Fleet Operations, CFO, Procurement, Network Planning | Named in the files |

## Files

| Path | What it contains | Used in |
|---|---|---|
| `sample-files/Contoso Freight - Finance pack Nov 2026.xlsx` | Summary, Variances, Maintenance detail and KPIs | Step 1 |
| `sample-files/Contoso Freight - Operating commentary Nov 2026.docx` | Five leaders' commentary | Step 1 |
| `sample-files/Contoso Freight - Decision log 12 Nov 2026.docx` | Decisions D-30 to D-35 and one action with no owner | Step 1 |
| `sample-files/month-2/` | December finance pack and commentary | Step 5 |
| `instructions.md` | Custom instructions | Step 2 |
| `prompts.md` | Every prompt and the chair's decisions to paste | Steps 4, 5 |
| `screenshots/` | Screenshots from our run | Reference |

## Steps

### 1. Save the files (Theo, 5 minutes)
Upload the three files in `sample-files/` to a OneDrive folder you own. Keep `month-2/` for step 5.

![Step 1](screenshots/01-files-in-onedrive.png)

### 2. Create the workspace (Theo, 5 minutes)
In `copilot.cloud.microsoft`, select **Workspaces**, then **Create a workspace**. Name it `Monthly business review – Contoso`, paste the description, select the three files and select **Create**.

```text
Contoso Freight's monthly business review. Each month we build one review agenda from the finance pack, the operating commentary and the decision log: the largest variances, the decisions still open and any variance without an owner. Finance checks the numbers and the chair records each decision.
```

![Step 2](screenshots/02-create-workspace.png)

Select the gear icon, then **Custom instructions**. Paste [instructions.md](instructions.md) and select **Save**.

![Custom instructions](screenshots/02-custom-instructions-dialog.png)

### 3. Invite finance and the chair (Theo, 2 minutes)
Select **Invite new members** and add the colleagues playing Raj and Andrea.

![Step 3](screenshots/03-invite-reviewers.png)

### 4. Build the review agenda (Theo, 10 minutes)
Type the two step 4 prompts from [prompts.md](prompts.md). Check that D-32 to D-35 are open, D-32 is overdue and overtime needs an owner. Then check that **Review agenda** appears under **Content**.

![Step 4](screenshots/04-starter-prompt.png)

![Review agenda](screenshots/04-review-agenda.png)

### 5. Check the numbers, record decisions, add next month (25 minutes)
- **5a. Raj** checks the agenda against the finance pack. Maintenance is a deferral, not a saving. He signs the page.
- **5b. Andrea** types the decisions on the page (text in [prompts.md](prompts.md)).
- **5c. Theo** adds the `month-2/` files and asks Copilot to update the agenda for 14 January. Overtime (D-36) needs an update from Ben.
- **5d. Ben** asks Copilot what he owes the 14 January review.

![Step 5a](screenshots/05-finance-check.png)
![Step 5b](screenshots/05-chair-decisions.png)
![Step 5c](screenshots/05-month-two.png)
![Step 5d](screenshots/05-next-reviewer.png)

## The same review, three ways

| Stage | Today: slides, email and a Word log | One Copilot chat | Copilot workspace |
|---|---|---|---|
| 1. Build the agenda | Theo rebuilds it over most of two days | A fast draft, but the decision log is still a separate Word file | The same draft, saved as a shared page with every open decision carried forward |
| 2. Check the numbers | Raj checks after it's sent. The maintenance "saving" goes in as written. | Raj needs the files and rules in his own chat | Copilot compares commentary with the pack and flags maintenance. Raj signs the page. |
| 3. In the meeting | 45 minutes on last month. Decisions go into minutes afterwards. | Same | Open decisions at the top. Andrea records decisions on the page. |
| 4. Next month | Theo rebuilds the log. Leaders ask Theo what they owe. | New chat, files attached again | Copilot updates the page and flags Ben's missing update. Ben asks Copilot. |
| Where decisions are kept | Minutes and a Word log | Minutes, a Word log and Theo's chat | The Review agenda page |
| Who can ask about open decisions | Theo | Theo | All nine leaders |

## Evidence from the run (4 December 2026)

![Unowned variance](screenshots/e1-unowned-variance.png)
![Maintenance deferral](screenshots/e2-maintenance-deferral.png)
![Decisions carried](screenshots/e3-decisions-carried.png)
![Ben's answer](screenshots/e4-ben-answer.png)

## Business value case (illustrative, fictional Contoso data)

| Headline | |
|---|---|
| Meeting time on last month's decisions | 45 → 15 minutes, nine leaders |
| Team time per review | 30.25h → 9.25h, including meeting time |
| Released time a year | **AUD 46,860** (12 reviews, 252 hours) |
| Overtime overrun with no owner | AUD 1.0m a month, until the first workspace review |

| Who | Today | One chat | Workspace |
|---|---|---|---|
| Theo, preparing (AUD 140/h) | 12h | 6h | 3h |
| Raj, checking (AUD 150/h) | 4h | 3h | 1.5h |
| 5 leaders, chasing and answering (AUD 220/h) | 7.5h | 5h | 2.5h |
| 9 leaders, meeting time on last month (AUD 260/h) | 6.75h | 4.5h | 2.25h |
| Total | 30.25h (AUD 5,685) | 18.5h (AUD 3,560) | 9.25h (AUD 1,780) |

- Saving: 5,685 − 1,780 = AUD 3,905 and 21 hours a review. A year: AUD 46,860 and 252 hours, 54 of them leadership meeting time.
- Rollout AUD 8,000. Net year 1: AUD 38,860. Return 4.9× (released time, not cash).
- **Follow-through value (separate, not added):** if an owner and plan cut one month's AUD 1.0m overtime overrun by a third, that is about AUD 333,000 for each month the owner is assigned earlier. The AUD 410k maintenance deferral was caught before it was reported as a saving.
- **What stays with people:** Andrea makes and records decisions. Raj checks and signs. Leaders write their own commentary. Theo sets the agenda.
- **How to prove it:** the next 3 reviews in a workspace against the last 3. Measure prep hours, minutes on last month, decisions updated by their due date, unowned variances and figures corrected. Extend to the three divisional reviews if meeting time on last month falls below 20 minutes and no large variance leaves a review without an owner.

### Conclusion: a workspace is the right tool for this job

- **Decisions don't get lost.** The chair records them on the agenda page, and next month Copilot shows who hasn't reported back.
- **Variances get an owner.** The AUD 1.0m-a-month overtime overrun got an owner at the first review run from the workspace.
- **The numbers are checked once.** A AUD 410k deferral wasn't presented as a saving.
- **The numbers add up.** 21 hours saved per review, AUD 46,860 a year against AUD 8,000 to roll out. Validate over three reviews before extending to the divisions.
