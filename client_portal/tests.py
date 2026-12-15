from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from .models import ProjectRequest, Conversation, Message
from .quotation_models import Quotation
from contracts.models import ContractTemplate, Contract


@override_settings(STORAGES={
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
})
class ClientPortalSecurityTests(TestCase):

    def setUp(self):
        self.client_a = User.objects.create_user(
            username="client_a", password="TestPass123!"
        )
        self.client_b = User.objects.create_user(
            username="client_b", password="TestPass123!"
        )
        self.staff = User.objects.create_user(
            username="portal_staff",
            password="TestPass123!",
            is_staff=True
        )

        self.project_a = self.create_project(self.client_a, "Project A")
        self.project_b = self.create_project(self.client_b, "Project B")

        self.conversation_a = Conversation.objects.create(
            project=self.project_a,
            client=self.client_a,
            subject="Client A conversation"
        )
        self.conversation_b = Conversation.objects.create(
            project=self.project_b,
            client=self.client_b,
            subject="Client B conversation"
        )

        self.quotation_a = Quotation.objects.create(
            project=self.project_a,
            total_amount="5000.00",
            deposit_percentage="50.00",
            scope_of_work="Client A scope",
            status="Sent"
        )
        self.quotation_b = Quotation.objects.create(
            project=self.project_b,
            total_amount="7000.00",
            deposit_percentage="50.00",
            scope_of_work="Client B scope",
            status="Sent"
        )

        self.template = ContractTemplate.objects.create(
            name="Test Agreement",
            content="Test agreement terms"
        )

        self.contract_a = self.create_contract(
            self.client_a, self.project_a, "Contract A"
        )
        self.contract_b = self.create_contract(
            self.client_b, self.project_b, "Contract B"
        )

    def create_project(self, user, title):
        return ProjectRequest.objects.create(
            client=user,
            service="Business website",
            project_title=title,
            description="Test project description",
            budget="Under R2,000"
        )

    def create_contract(self, user, project, title):
        return Contract.objects.create(
            template=self.template,
            client=user,
            project=project,
            title=title,
            content="Test contract content",
            status="Sent",
            valid_until=timezone.localdate() + timedelta(days=10)
        )

    def test_dashboard_only_shows_own_projects(self):
        self.client.login(username="client_a", password="TestPass123!")
        response = self.client.get(reverse("client_dashboard"))

        self.assertEqual(response.status_code, 200)
        project_ids = list(
            response.context["projects"].values_list("id", flat=True)
        )
        self.assertIn(self.project_a.id, project_ids)
        self.assertNotIn(self.project_b.id, project_ids)

    def test_quotation_list_only_shows_own_quotations(self):
        self.client.login(username="client_a", password="TestPass123!")
        response = self.client.get(reverse("my_quotations"))

        self.assertEqual(response.status_code, 200)
        quotation_ids = [
            quotation.id for quotation in response.context["quotations"]
        ]
        self.assertIn(self.quotation_a.id, quotation_ids)
        self.assertNotIn(self.quotation_b.id, quotation_ids)

    def test_client_can_accept_own_quotation(self):
        self.client.login(username="client_a", password="TestPass123!")

        response = self.client.post(
            reverse("my_quotations"),
            {
                "quotation_id": self.quotation_a.id,
                "action": "accept"
            }
        )

        self.assertEqual(response.status_code, 302)
        self.quotation_a.refresh_from_db()
        self.assertEqual(self.quotation_a.status, "Accepted")

    def test_client_cannot_accept_another_clients_quotation(self):
        self.client.login(username="client_a", password="TestPass123!")

        response = self.client.post(
            reverse("my_quotations"),
            {
                "quotation_id": self.quotation_b.id,
                "action": "accept"
            }
        )

        self.assertEqual(response.status_code, 404)
        self.quotation_b.refresh_from_db()
        self.assertEqual(self.quotation_b.status, "Sent")

    def test_client_can_decline_own_quotation(self):
        self.client.login(username="client_a", password="TestPass123!")

        response = self.client.post(
            reverse("my_quotations"),
            {
                "quotation_id": self.quotation_a.id,
                "action": "decline"
            }
        )

        self.assertEqual(response.status_code, 302)
        self.quotation_a.refresh_from_db()
        self.assertEqual(self.quotation_a.status, "Declined")

    def test_message_inbox_only_shows_own_conversations(self):
        self.client.login(username="client_a", password="TestPass123!")
        response = self.client.get(reverse("message_inbox"))

        self.assertEqual(response.status_code, 200)
        conversation_ids = [
            item.id for item in response.context["conversations"]
        ]
        self.assertIn(self.conversation_a.id, conversation_ids)
        self.assertNotIn(self.conversation_b.id, conversation_ids)

    def test_client_cannot_open_another_clients_conversation(self):
        self.client.login(username="client_a", password="TestPass123!")

        response = self.client.get(
            reverse(
                "conversation_detail",
                args=[self.conversation_b.id]
            )
        )

        self.assertEqual(response.status_code, 403)

    def test_client_cannot_access_another_clients_message_updates(self):
        self.client.login(username="client_a", password="TestPass123!")

        response = self.client.get(
            reverse(
                "conversation_updates",
                args=[self.conversation_b.id]
            )
        )

        self.assertEqual(response.status_code, 403)

    def test_client_cannot_open_another_clients_contract(self):
        self.client.login(username="client_a", password="TestPass123!")

        response = self.client.get(
            reverse("contract_detail", args=[self.contract_b.id])
        )

        self.assertEqual(response.status_code, 403)

    def test_contract_list_only_shows_own_contracts(self):
        self.client.login(username="client_a", password="TestPass123!")
        response = self.client.get(reverse("contract_list"))

        self.assertEqual(response.status_code, 200)
        contract_ids = [
            contract.id for contract in response.context["contracts"]
        ]
        self.assertIn(self.contract_a.id, contract_ids)
        self.assertNotIn(self.contract_b.id, contract_ids)

    def test_staff_can_view_all_contracts(self):
        self.client.login(username="portal_staff", password="TestPass123!")
        response = self.client.get(reverse("contract_list"))

        self.assertEqual(response.status_code, 200)
        contract_ids = [
            contract.id for contract in response.context["contracts"]
        ]
        self.assertIn(self.contract_a.id, contract_ids)
        self.assertIn(self.contract_b.id, contract_ids)

    def test_staff_can_view_all_conversations(self):
        self.client.login(username="portal_staff", password="TestPass123!")
        response = self.client.get(reverse("message_inbox"))

        self.assertEqual(response.status_code, 200)
        conversation_ids = [
            item.id for item in response.context["conversations"]
        ]
        self.assertIn(self.conversation_a.id, conversation_ids)
        self.assertIn(self.conversation_b.id, conversation_ids)
