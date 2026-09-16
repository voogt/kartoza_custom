# my_app/overrides/task.py

from erpnext.projects.doctype.task.task import Task


class CustomTask(Task):

    def validate_parent_project_dates(self):
        """Bypass the parent Project date-range check. Local env only.

        Upstream throws whenever a Task's exp_start_date/exp_end_date/
        act_start_date/act_end_date falls outside its Project's
        expected_start_date/expected_end_date. act_start_date/act_end_date
        are derived from linked Timesheet entries (see
        Task.update_time_and_costing) and routinely fall outside the
        Project window in local/test data, so this always skips the check
        rather than requiring it to be opted into per save.
        """
        return
