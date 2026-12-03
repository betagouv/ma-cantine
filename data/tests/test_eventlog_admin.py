from django.contrib import admin
from django.test import RequestFactory, TestCase

from data.admin.eventlog import EventLogAdmin, EventLogCommandTriggerListFilter
from data.factories import EventLogFactory, UserFactory
from data.models import EventLog


class EventLogCommandTriggerListFilterTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = UserFactory(is_staff=True, is_superuser=True)
        cls.event_log_cron = EventLogFactory(
            category=EventLog.Category.COMMAND, name="user_update_data", data={"trigger": "cron"}
        )
        cls.event_log_manual = EventLogFactory(
            category=EventLog.Category.COMMAND, name="user_update_data", data={"trigger": "manual"}
        )
        cls.event_log_without_trigger = EventLogFactory(category=EventLog.Category.COMMAND, name="user_update_data")

    def setUp(self):
        self.model_admin = EventLogAdmin(EventLog, admin.site)

    def get_changelist_queryset_and_trigger_filter(self, params):
        request = RequestFactory().get("/", params)
        request.user = self.user
        changelist = self.model_admin.get_changelist_instance(request)
        # filters without choices (has_output() False) are left out of filter_specs by Django
        trigger_filter = next(
            (
                filter_spec
                for filter_spec in changelist.filter_specs
                if isinstance(filter_spec, EventLogCommandTriggerListFilter)
            ),
            None,
        )
        return changelist.get_queryset(request), trigger_filter

    def test_hidden_without_command_category(self):
        for params in [{}, {"category__exact": EventLog.Category.IMPORT}]:
            with self.subTest(params=params):
                _, trigger_filter = self.get_changelist_queryset_and_trigger_filter(params)
                self.assertIsNone(trigger_filter)

    def test_shown_with_command_category(self):
        _, trigger_filter = self.get_changelist_queryset_and_trigger_filter(
            {"category__exact": EventLog.Category.COMMAND}
        )
        self.assertEqual([value for value, _ in trigger_filter.lookup_choices], ["cron", "manual"])

    def test_filter_by_trigger(self):
        for trigger, expected_event_log in [("cron", self.event_log_cron), ("manual", self.event_log_manual)]:
            with self.subTest(trigger=trigger):
                queryset, _ = self.get_changelist_queryset_and_trigger_filter(
                    {"category__exact": EventLog.Category.COMMAND, "trigger": trigger}
                )
                self.assertEqual(list(queryset), [expected_event_log])
