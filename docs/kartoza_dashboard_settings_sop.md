# SOP: Setting Up Kartoza Dashboard Settings

1. What this tool is for

Kartoza Dashboard Settings lets you create named, reusable "filter" presets for the Kartoza Dashboard. Each preset is a named bundle of charts - once created, it appears as an option in the chart-filter dropdown at the top of the Kartoza Dashboard, so a user can switch between "show everything" and a curated subset of charts (e.g. only the finance charts, or only the sales pipeline charts) without hunting through the full chart list every time.

2. Where to find it

- Settings: Awesomebar search "Kartoza Dashboard Settings", or go to `/app/kartoza-dashboard-settings`. Only users with the System Manager role can create or edit these.
- The dashboard that consumes them: Awesomebar search "Kartoza Dashboard", or go to `/app/kartoza-dashboard`. Visible to System Manager and HR Manager roles.

3. Fields on a Kartoza Dashboard Settings record

- Filter Title: the name of this preset. This is the exact text shown in the dashboard's dropdown, so make it something a user will recognise (e.g. "Finance Overview", "Sales Pipeline"). This field must be unique - you can't create two presets with the same title.
- Chart Selection: a table where each row is one chart to include in this preset. Each row has a single field, Chart Type, which is a dropdown of every chart currently available on the Kartoza Dashboard (Staff Count, Utilisation, Billable Hours, Overhead Cost Pty, Devops Salary Cost, Income Forecast by Month, and so on).

4. Creating a new preset (step by step)

1. Open Kartoza Dashboard Settings and click New.
2. Fill in Filter Title with the name you want users to see in the dropdown.
3. In the Chart Selection table, click "Add Row" and pick a Chart Type from the dropdown. Repeat for every chart you want included in this preset - there's no limit on how many rows you add.
4. Save the document.
5. Go to the Kartoza Dashboard page and refresh it (or open it fresh) - the new Filter Title now appears as an option in the filter dropdown, alongside the built-in "Show All" option.

5. How the preset behaves on the dashboard

- "Show All" (the default dropdown option, not something you configure here) ignores every preset and renders every chart the dashboard knows how to draw.
- Picking a named preset filters the dashboard down to only the charts listed in that preset's Chart Selection table, in response to the user picking a date range and clicking "Load Chart".
- If a preset's Chart Selection table is empty (or ends up matching none of the dashboard's current charts), the dashboard shows "No charts configured for the selected filter." instead of any charts - check the Chart Selection rows if a preset appears to show nothing.

6. Editing or removing charts from an existing preset

- Open the existing Kartoza Dashboard Settings record, add or delete rows in the Chart Selection table as needed, and save. Changes apply immediately the next time anyone loads that filter on the dashboard - there's no separate publish step.
- To retire a preset entirely, delete the Kartoza Dashboard Settings record. It disappears from the dashboard dropdown next time the page is loaded; it does not delete or affect the underlying charts themselves, since those are shared across all presets.

7. Things to watch out for

- The Chart Type options are a fixed list maintained in code - if a chart you want isn't in the dropdown, it means that chart hasn't been wired up on the dashboard yet; it's a development task, not something fixable from this settings screen.
- Filter Title is what users see and select by, so avoid renaming an existing preset casually - anyone relying on that name (bookmarks, shared instructions, screenshots) will need to know it changed.
- A single chart can be included in as many different presets as you like; presets don't "use up" or hide a chart from other presets.
- Creating a preset here only affects the Kartoza Dashboard filter dropdown - it has no effect on the separate Kartoza Projects Dashboard page.
