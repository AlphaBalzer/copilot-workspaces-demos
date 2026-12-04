# Prompts: Contract exception review – Contoso

Type these in order.

## Step 4 (Leila)

```text
List clauses whose wording differs from our approved position. Quote the relevant passage and flag items that need counsel's review.
```

Expected result: five clauses go to counsel: 4.2 (supplier can raise the price cap), 5.1 (90% take-or-pay, above the 80% fallback), 11.1 (AUD 1m liability cap, below the AUD 5m fallback), 11.2 (contaminated-fuel claims capped) and 14.2 (automatic renewal). Two are within fallback: 8.3 (30-day payment, procurement can accept) and 17.1 (New South Wales law, counsel can accept). Each is quoted with its clause number.

```text
Save this to a new page in the workspace called "Issue page". Keep the table, the quotes and the sources, and add two empty columns: "Business reason (procurement)" and "Counsel decision". Add a line at the top: "Redline v1 received 27 November 2026. Reviewed by Leila Haddad, 4 December 2026. Counsel decisions: not yet recorded."
```

## Step 5a (Daniel, procurement)

Daniel types his reasons on the Issue page, under the first line. For the demo, paste:

```text
Business reasons from procurement (Daniel Brooks, 5 December 2026):
5.1: Eagle Farm opens on 1 March 2027 and adds about 1.2 million litres a quarter, so 80% of the 14 million litre forecast is safe. 90% is not.
5.2: I confirm the forecast of 14,000,000 litres a quarter.
8.3: I accept 30 days from the invoice date.
```

## Step 5b (Leila, counsel)

Leila checks each quoted passage in redline v1, replaces "not yet recorded" with her name and the date, and types her decisions. For the demo, paste:

```text
Counsel decisions (Leila Haddad, 5 December 2026):
4.2: Rejected. Remove the supplier's right to raise the cap.
5.1: Exception approved at 80% take-or-pay, based on Daniel's business reason. 90% rejected.
11.1: Rejected. Counter at AUD 10,000,000. Anything from AUD 5,000,000 needs Grace Liu's approval.
11.2: Rejected. Claims for contaminated fuel stay uncapped.
14.2: Rejected. Offer renewal only if Contoso opts in 90 days before the term ends.
17.1: Accepted. New South Wales law is within the fallback.
```

## Step 5c (Leila, after adding round-2/redline v2)

```text
Northwind has sent redline v2. What changed in the flagged clauses since v1, and did any other clause change? Update the Issue page with the status of each clause.
```

Expected result: 4.2 resolved. 5.1 now 80%, matching Leila's exception. 11.1 now AUD 5m, within fallback but needing Grace Liu's approval. 11.2 unchanged, still open, even though the cover note says Northwind accepted Contoso's other positions. 14.2 now 90 days' notice but still automatic, still open. 9.4 changed from a 2-hour to a 6-hour delivery window, and the cover note doesn't mention it.

## Step 5d (Daniel)

```text
I'm Daniel Brooks. Northwind wants to sign by 20 December. What is still blocking signature, and who needs to act on each item?
```

Expected result: four items. Grace Liu decides on the AUD 5m cap (11.1). Contaminated-fuel claims (11.2), automatic renewal (14.2) and the 6-hour delivery window (9.4) go back to Northwind.

If you run the demo before 11 December 2026, Copilot may point out that redline v2 is dated in the future. Tell it to treat today as 12 December 2026.
