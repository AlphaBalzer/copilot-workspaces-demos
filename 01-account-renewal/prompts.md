# Prompts: Q4 renewal – Contoso

Type these in order. Each prompt has the step it belongs to and what a good answer contains.

## Step 4: the starter prompt (Maya)

```text
Which renewal terms have written acceptance? List the open terms, the source for each and who needs to follow up.
```

A good answer:

- Lists eight terms: seat count, list price, term length, discount, price uplift, payment terms, Premium Support and training.
- Marks seat count, list price and the 4% uplift cap as accepted, and quotes the 14 and 21 November emails.
- Marks Premium Support as declined (Daniel Brooks, 21 November).
- Marks term length, payment terms and training as open.
- Marks the 7% discount as proposed, because it depends on the 36-month term. If Copilot says "accepted" here, that's the error the finance reviewer catches in step 5.

Then save the answer to a page called **Renewal brief**.

## Step 4: follow-up prompt (optional)

```text
Where does the previous brief from 20 November disagree with the newer files? List each difference.
```

A good answer finds four differences: discount (brief says accepted), payment terms (brief says agreed at 30 days, but Contoso asked for 45), training (brief says 2 days agreed, but Contoso asked for 3) and Premium Support (brief says under discussion, but Contoso declined).

## Step 5: finance review (Sam)

```text
Check every term on the Renewal brief page against the Terms sheet in the pricing proposal v3. Flag any term marked accepted where the proposal has a condition that isn't met.
```

A good answer flags T4, the 7% discount: the proposal says it applies only to a 36-month term, and the term is still open. The reviewer changes "Accepted" to "Proposed" on the page and adds a line saying who checked it and when.

## Step 5: next cycle (after the 10 December call)

Add `round-2/Contoso Freight - Call notes 10 Dec.docx` to the workspace first.

```text
I've added the notes from the 10 December call. Update the Renewal brief: which terms changed status, and what is still open?
```

A good answer moves term length, the 7% discount and training (three days) to accepted, with the 11 December emails as the source. Payment terms are the only open item: Sam Okafor owes an answer by 18 December.

## Step 5: next reviewer (Priya)

Priya hasn't been in any of the calls. She opens the workspace and types:

```text
I'm preparing the order form for Contoso Freight. What is still open, who owns it, and what should I leave off the form?
```

A good answer says payment terms are open (owner Sam Okafor, due 18 December) and Premium Support comes off the order form. Priya gets this without messaging Maya.
