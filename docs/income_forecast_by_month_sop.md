# SOP: "Income Forecast by Month" Chart (Kartoza Dashboard)

1. What this chart shows

A forward-looking forecast of expected income, bucketed by the calendar month it's due, using three bars per month: Sales Invoices (Outstanding), Sales Orders (Uninvoiced), and Quotations (Open Pipeline). Unlike the other dashboard charts, this one is not filtered by the start/end date pickers - it always looks at all open documents and only ever shows the current month onward, since past-due months aren't useful in a forward-looking forecast.

2. Where the data comes from

- Sales Invoices (Outstanding): submitted Sales Invoices that are not Cancelled, Returned, Credit Note Issued, or Draft, and that still have an unpaid (outstanding) amount.
- Sales Orders (Uninvoiced): submitted Sales Orders that are not Cancelled, Closed, or Draft, where the order's total is more than what has been invoiced against it so far.
- Quotations (Open Pipeline): Quotations still sitting in Draft or Open status - i.e. not yet won (converted) or lost, so none of the value has been invoiced or paid yet.
- Each document's due date(s) come from its Payment Schedule (the installment table on Sales Invoice/Sales Order/Quotation) - this is what determines which month a document's remaining value is forecast into.

3. How the monthly numbers are calculated

For each of the three document types:

1. Work out how much of the document's value is still outstanding:
   - Sales Invoice: the invoice's outstanding (unpaid) amount.
   - Sales Order: order total minus the amount already invoiced against it.
   - Quotation: the full quotation amount (nothing has been invoiced yet by definition).

2. Look at the document's Payment Schedule (its installment due dates and amounts). If a document has no payment schedule, or its installments add up to zero, it is skipped entirely - it contributes nothing to the forecast, even if it genuinely has an outstanding amount.

3. Split the outstanding amount across the document's own installments, in proportion to each installment's share of the total scheduled amount. For example, if a document has two installments of equal size, half its outstanding amount is allocated to each installment's due date.

4. Each installment's due date is rounded down to the first of its month, and its allocated amount is added into that month's bucket for that document type (Sales Invoice / Sales Order / Quotation).

5. Currency: for Kartoza (Pty) Ltd documents, the amount is used as-is (already Rand). For Kartoza Unipessoal Lda documents (billed in EUR), the amount is converted to Rand using the current EUR-to-ZAR exchange rate - the live rate at the time the dashboard is loaded, not a historical rate for that document's due date.

6. Only months from the current month onward are kept; any bucket that fell in a past month (e.g. from an overdue installment) is dropped rather than shown or rolled into the current month.

7. A "Total Forecasted Income" card is shown, summing all three series across all displayed months.

4. Drilling into a number

Clicking a bar/cell on this chart opens a dialog listing the individual documents behind that month + dataset combination - it re-runs the same allocation logic as above but returns one row per contributing document/installment instead of a single total, showing the document (with a link to open it), company, installment due date, the document's total remaining amount, that installment's share of the document (%), and its Rand contribution to the month. This is the fastest way to check where a number on the chart came from without re-deriving it by hand.

5. Where to check the numbers manually

- Sales Invoices (Outstanding): open the Sales Invoice list, filter by Status not in Cancelled/Return/Credit Note Issued/Draft (i.e. a submitted invoice), and look at the Outstanding Amount field, then check the invoice's Payment Schedule tab for its installment due dates.
- Sales Orders (Uninvoiced): open the Sales Order list, filter by Status not in Cancelled/Closed/Draft, and compare the order's Total against how much has already been invoiced against it (visible on the order's own Payment Schedule / billing status), then check its Payment Schedule tab.
- Quotations (Open Pipeline): open the Quotation list, filter by Status = Draft or Open, and check the Grand Total and Payment Schedule tab.
- In all three cases, if the Payment Schedule tab is empty, that document will not appear anywhere on this chart.

6. Things to watch out for

- Documents with no Payment Schedule are silently excluded from the forecast entirely, even if they have a real outstanding balance - if a big invoice or order seems to be "missing" from the forecast, check whether it has a payment schedule set up.
- The exchange rate used for Kartoza Unipessoal Lda (EUR) documents is always today's live rate, not the rate on the document's own due date - so reloading the dashboard on a different day can shift the Rand value of the same underlying EUR documents.
- Overdue installments (due date in the past) simply disappear from this chart rather than being folded into the current month - the forecast is strictly forward-looking, so it will understate total outstanding value if there are old overdue installments.
- A Quotation drops off this chart the moment it's no longer Draft/Open (e.g. once it's won and converted to a Sales Order) - the value doesn't vanish, it should reappear under Sales Orders (Uninvoiced) instead, provided the resulting Sales Order has its own Payment Schedule.
- This chart ignores the dashboard's start/end date pickers entirely - changing those dates has no effect on this chart's numbers.
