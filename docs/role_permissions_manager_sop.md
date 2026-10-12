# SOP: Using the Role Permissions Manager

1. What this tool is for

The Role Permissions Manager is where you control what each Role is allowed to do on each Document Type (DocType) - e.g. can the "Sales User" role read Sales Orders, can they create them, can they delete them. Permissions are always set on a Role, never on an individual user directly - a user gets access by having a Role assigned to their User record that in turn has the relevant permission rules here.

2. Where to find it

Go to the Awesomebar (search bar at the top) and search "Role Permissions Manager", or navigate directly to `/app/permission-manager`. Only users with the System Manager role can see or use this page.

3. The screen layout

- Document Type field: a Link field to pick which DocType you want to manage permissions for.
- Roles field: a Link field to pick a specific Role instead (or in addition). You can fill in either field, both, or just one - the table below updates based on whichever you've picked.
- Permission table: once you've picked a DocType and/or Role, this shows one row per existing permission rule (same DocType + Role can have multiple rows, one per Permission Level - see section 5).
- "Add A New Rule" button (top right, primary action): opens a dialog to create a brand-new DocType + Role + Permission Level combination.
- "Restore Original Permissions" button (secondary action, only shown once a DocType is selected): wipes out any custom changes for that DocType and puts back the permissions it shipped with.
- "Set User Permissions" button (top, next to the fields): shortcut to the User Permission list, which is a separate, more granular mechanism for restricting a user to specific records (see section 9).

4. The permission table, row by row

Each row represents one rule: a Role, at one Permission Level, for one DocType, with a set of checkboxes for what that Role can do at that level. The columns are:

- Document Type - which DocType the rule applies to.
- Role - the Role the rule applies to. Click the Role name to see which users currently have that Role (pops up a list, with a "View all" link if there are more than 5).
- Level - the Permission Level (0, 1, 2, ...). See section 5.
- Permissions - the checkboxes for this rule (see below).
- A red delete button to remove that rule entirely.

The checkboxes available on a Level 0 row are: Select, Read, Write, Create, Delete, Submit, Cancel, Amend, Print, Email, Report, Import, Export, Share. ("Submit", "Cancel" and "Amend" only appear if the DocType is submittable, e.g. Sales Invoice - they don't make sense for simple master data like Item.) On a Level 0 row for the Role, there's also an "Only if Creator" checkbox next to the Role name - see section 7.

On rows above Level 0, only Read and Write are available - higher levels are field-level permissions, not whole-document permissions (see section 5).

What each checkbox actually controls:

- Select: can search/pick the record (e.g. in a Link field) without being able to open and view the full document.
- Read: can open and view the document.
- Write: can edit an existing document they already have access to.
- Create: can make new documents of this type.
- Delete: can delete documents (normally only Draft/Cancelled ones).
- Submit / Cancel / Amend: can submit a draft, cancel a submitted document, or amend a cancelled one (submittable DocTypes only).
- Print: can print or download a PDF of the document.
- Email: can email the document from within the document.
- Report: can access reports built on this DocType.
- Import: can use the Data Import tool to bulk create/update this DocType.
- Export: can export data from the report/list view.
- Share: can share a specific document with another user, outside of their normal role-based access.

Every checkbox click saves immediately - there is no separate "Save" button on this page.

5. Permission Levels (0 vs higher)

- Level 0 is the document-level rule: it governs whether the Role can access the document at all, and with what rights (read/write/create/etc.).
- If a Role has no Level 0 access to a DocType, any higher-level rules for that Role on that DocType are meaningless - they're never reached.
- Levels 1 and above are field-level rules. In Customize Form (or in the DocType's field list for custom apps), individual fields can be assigned a Permission Level higher than 0. A Role then needs a matching Level-N rule here, with Read and/or Write ticked, to see or edit that specific field. This is how you hide or lock a single field (e.g. a salary figure) from a Role that otherwise has general access to the rest of the document.

6. How to give a Role access to a DocType (step by step)

1. Open the Role Permissions Manager and select the Document Type.
2. If a row for the Role you want already exists, just tick the checkboxes you need (e.g. Read, Write) - it saves immediately.
3. If no row exists yet for that Role, click "Add A New Rule", pick the Role and the Permission Level (use 0 for normal document access), click Add. A new row appears; tick the rights you want on it.

7. Restricting a Role to only their own records ("Only if Creator")

On a Level 0 row, ticking "Only if Creator" (next to the Role name) restricts that Role so it can only access documents it created itself, not every document of that type. This is a quick way to scope a Role down without setting up full User Permissions. Note: if "Only if Creator" is ticked, the "Report" checkbox for that row is forced off and hidden - a Role restricted to its own records can't also be given blanket report access, since that would leak other users' records.

8. Removing or resetting rules

- To remove a single rule: click the red delete button on its row. (The system won't let you delete the very last remaining rule for a DocType - there must always be at least one.)
- To undo all custom changes for a DocType and go back to what it shipped with: select the DocType, click "Restore Original Permissions", and confirm. This is useful if trial-and-error changes have left a DocType's permissions in a confusing state.

9. User Permissions (different from this screen, but related)

The "Set User Permissions" button links to a separate feature for restricting an individual user to specific records (e.g. "this user can only see Projects belonging to Customer X"), rather than controlling what a Role can do in general. Role Permissions Manager controls capabilities (read/write/create/etc.) per Role; User Permissions restricts which specific records a user can see, layered on top of whatever their Roles already allow.

10. Things to watch out for

- Changes take effect immediately and apply to every user with that Role - there's no draft/review step, so double-check the Role and DocType you've selected before ticking boxes, especially Delete.
- As a best practice, avoid creating near-duplicate permission rules across multiple Roles for the same purpose - it's generally better to assign multiple Roles to a user than to copy-paste the same rule under a new Role name, since the former is far easier to audit later.
- A Role with Level 0 access but none of its field-level (Level 1+) rules will still see the document, just without whichever fields are gated behind those higher levels - don't assume a Level 0 "Read" tick alone gives full visibility of every field if the DocType uses field-level permission levels.
- The "Mask" permission mentioned in Frappe's general documentation (for masking sensitive field values) is not one of the checkboxes on this screen in this version - field masking is configured via Customize Form instead, not here.
- "Restore Original Permissions" is destructive to any customization done here for that DocType - any custom rules or tweaks for that DocType are lost, not just reverted to a prior save point.
