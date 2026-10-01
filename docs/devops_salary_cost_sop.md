# SOP: Devops Dashboard Charts (Kartoza Dashboard)

Chart A: "Devops Salary Cost"

1. What this chart shows

For each month in the selected date range, the chart shows the total cost of staffing the Devops- K department, split into two bars: Salaried Staff and Contractor. Stacked together, the two bars are the full monthly cost of that department.

2. Where the data comes from

- Salaried Staff cost comes from Salary Slips - specifically the gross pay recorded on any Salary Slip where the employee's department is Devops- K and the posting date falls in that month.
- Contractor cost comes from Purchase Invoices - Kartoza has one permanent Devops- K staff member who is paid as a contractor rather than through payroll. His invoices are raised against two supplier records, "Tharanath Prabhu USD" and "Tharanath Prabhu ZAR". The chart adds up submitted Purchase Invoices against those two suppliers for the month.
- The Employee record is checked once, only to confirm that this contractor is still listed under the Devops- K department.

No currency conversion is applied anywhere in this chart - both the salary figures and the invoice figures are taken as-is in Rand.

3. How the monthly numbers are calculated

For each month in the range:

1. Add up gross pay from every Salary Slip posted that month for the Devops- K department. This becomes the "Salaried Staff" value. If there is no Salary Slip for the department that month, this value is 0. Note that this total is not limited to submitted slips - a Draft or even a Cancelled Salary Slip in that month would still be counted.

2. Work out the "Contractor" value:
   - First check whether the contractor already has a submitted Salary Slip for that month. If he does, the contractor cost is 0 for that month - the assumption is he was paid through payroll instead, so his invoice (if any) shouldn't be double-counted.
   - If he does not have a submitted Salary Slip that month, add up his submitted Purchase Invoices (against either of his two supplier records) posted in that month. That total becomes the "Contractor" value.

3. Label the month (e.g. "March-2026") and store both values so they can be plotted as a stacked bar for that month.

4. Where to check the numbers manually

- Salaried Staff: open the Salary Slip list, filter by Department = "Devops- K" and Posting Date within the month, and sum the Gross Pay column. Remember this includes Draft/Cancelled slips, which the dashboard does not exclude.
- Contractor: open the Purchase Invoice list, filter by Supplier = "Tharanath Prabhu USD" or "Tharanath Prabhu ZAR", Posting Date within the month, and Status = Submitted, and sum the Grand Total column. If he has a submitted Salary Slip that same month, the chart will show 0 for Contractor regardless of any invoices.

5. Related chart

The "Total Department Cost Pty" chart (the all-departments salary chart) folds this same contractor cost into Devops- K's single bar. "Devops Salary Cost" just breaks that one department's number back out into its Salaried Staff vs Contractor pieces.

6. Things to watch out for

- Draft or Cancelled Salary Slips still count toward Salaried Staff for the month - if a number looks too high, check for slips that were never submitted or were later cancelled.
- The contractor mapping (which employee, which suppliers) is hardcoded in the dashboard code, not read from any settings screen. If Kartoza starts paying a different Devops- K employee this way, or renames either supplier record, someone needs to update the code directly - the chart will silently show 0 for Contractor otherwise.
- A month can legitimately show 0 for both bars if there was no salary slip and no qualifying invoice that month - this is not necessarily an error.

Chart B: "Devops (Hosting) Cost vs Revenue"

1. What this chart shows

For each month in the selected date range, the chart compares what Kartoza pays out for hosting against what it earns from hosting, using three bars: Purchase Cost (Hosting Suppliers), Sales Revenue (Hosting + GeoHosting Items), and Frappe Hosting (Frappe ERPNext). It's a straightforward "money out vs money in" view for the hosting side of the Devops business, rather than a staffing cost view like Chart A.

2. Where the data comes from

- Purchase Cost comes from Purchase Invoices raised against any supplier whose Supplier Group is set to "Hosting" (e.g. cloud/server providers). Only submitted invoices posted in that month are counted.
- Sales Revenue comes from Sales Invoices, specifically line items whose Item Group is "Hosting" or "GeoHosting". Only invoices that are fully Paid (not just submitted) are counted, using their posting date.
- Frappe Hosting is pulled out as its own bar because Kartoza's own site runs on Frappe Cloud, billed through the supplier record "Frappe ERPNext" - but that supplier sits under the "Accounting" supplier group rather than "Hosting", so it would otherwise be missed by the Purchase Cost bar above. This bar separately sums submitted Purchase Invoices against that one supplier for the month.

3. How the monthly numbers are calculated

For each month in the range:

1. Purchase Cost: sum the invoice totals of all submitted Purchase Invoices posted that month where the supplier belongs to the "Hosting" supplier group.
2. Sales Revenue: sum the line-item amounts from Sales Invoices posted that month where the invoice is fully Paid and the item belongs to the "Hosting" or "GeoHosting" item group.
3. Frappe Hosting: sum the invoice totals of all submitted Purchase Invoices posted that month against the "Frappe ERPNext" supplier specifically.
4. Currency handling: for Kartoza (Pty) Ltd records the amount is used as-is (already Rand). For records belonging to the other company (Kartoza Unipessoal Lda, which bills in EUR) the amount is converted to Rand using the current EUR-to-ZAR exchange rate before being added in. This conversion rate is the live rate at the time the dashboard is loaded, not a historical rate for that specific month - see caveat below.
5. Label the month and store the three totals so they can be plotted as three separate bars for that month.

4. Where to check the numbers manually

- Purchase Cost: open the Purchase Invoice list, filter by Posting Date within the month and Status = Submitted, then check each invoice's Supplier - if the supplier's Supplier Group is "Hosting", include it, and sum the Grand Total column.
- Sales Revenue: open the Sales Invoice list, filter by Posting Date within the month and Status = Paid, then look at the line items on each invoice for ones in the "Hosting" or "GeoHosting" item group, and sum those line amounts.
- Frappe Hosting: open the Purchase Invoice list, filter by Supplier = "Frappe ERPNext", Posting Date within the month, and Status = Submitted, and sum the Grand Total column.

5. Things to watch out for

- The exchange rate used for any Kartoza Unipessoal Lda (EUR) invoices is always today's live rate, not the rate on the invoice's own posting date - so re-running the dashboard on a different day can shift historical months' totals slightly, even though nothing about those invoices changed.
- Sales Revenue only counts invoices with status Paid. A large hosting invoice that has been sent but not yet paid will not show up as revenue yet, even though the cost side (Purchase Cost) counts as soon as a Purchase Invoice is submitted - so the two bars are not perfectly apples-to-apples on timing.
- If a hosting supplier's Supplier Group is changed away from "Hosting" (or a new hosting supplier is added without setting that group), its cost will silently disappear from the Purchase Cost bar.
- Frappe Hosting is deliberately kept separate rather than folded into Purchase Cost - don't assume it's already included when reading the Purchase Cost bar on its own.
