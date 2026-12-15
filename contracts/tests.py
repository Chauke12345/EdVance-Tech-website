from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from client_portal.models import ProjectRequest
from .models import ContractTemplate, Contract, DigitalSignature


@override_settings(STORAGES={
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
})
class ContractSecurityTests(TestCase):

    def setUp(self):
        self.client_user = User.objects.create_user(
            username="contract_client",
            password="TestPass123!",
            first_name="Test",
            last_name="Client"
        )
        self.other_user = User.objects.create_user(
            username="other_client",
            password="TestPass123!"
        )
        self.staff = User.objects.create_user(
            username="contract_staff",
            password="TestPass123!",
            is_staff=True
        )

        self.project = ProjectRequest.objects.create(
            client=self.client_user,
            service="Business website",
            project_title="Contract Test Project",
            description="Test project",
            budget="Under R2,000"
        )

        self.template = ContractTemplate.objects.create(
            name="Test Contract Template",
            content="Test contract terms"
        )

        self.contract = self.create_contract(
            self.client_user, "Sent"
        )

    def create_contract(self, user, status):
        project = self.project
        return Contract.objects.create(
            template=self.template,
            client=user,
            project=project,
            title="Test Contract",
            content="These are the agreement terms.",
            status=status,
            valid_until=timezone.localdate() + timedelta(days=10)
        )

    def test_client_can_view_own_contract(self):
        self.client.login(
            username="contract_client",
            password="TestPass123!"
        )

        response = self.client.get(
            reverse("contract_detail", args=[self.contract.id])
        )

        self.assertEqual(response.status_code, 200)

    def test_viewing_sent_contract_changes_status_to_viewed(self):
        self.client.login(
            username="contract_client",
            password="TestPass123!"
        )

        self.client.get(
            reverse("contract_detail", args=[self.contract.id])
        )

        self.contract.refresh_from_db()
        self.assertEqual(self.contract.status, "Viewed")
        self.assertIsNotNone(self.contract.viewed_at)

    def test_client_can_sign_own_contract(self):
        self.client.login(
            username="contract_client",
            password="TestPass123!"
        )

        response = self.client.post(
            reverse("contract_detail", args=[self.contract.id]),
            {
                "signer_full_name": "Test Client",
                "typed_signature": "Test Client",
                "accept_terms": "on"
            }
        )

        self.assertEqual(response.status_code, 302)

        self.contract.refresh_from_db()
        self.assertEqual(self.contract.status, "Signed")
        self.assertIsNotNone(self.contract.signed_at)

        signature = DigitalSignature.objects.get(
            contract=self.contract
        )
        self.assertEqual(signature.signer, self.client_user)
        self.assertEqual(signature.signer_full_name, "Test Client")
        self.assertEqual(signature.typed_signature, "Test Client")

    def test_other_client_cannot_view_contract(self):
        self.client.login(
            username="other_client",
            password="TestPass123!"
        )

        response = self.client.get(
            reverse("contract_detail", args=[self.contract.id])
        )

        self.assertEqual(response.status_code, 403)

    def test_staff_cannot_sign_client_contract(self):
        self.client.login(
            username="contract_staff",
            password="TestPass123!"
        )

        response = self.client.post(
            reverse("contract_detail", args=[self.contract.id]),
            {
                "signer_full_name": "Staff Member",
                "typed_signature": "Staff Member",
                "accept_terms": "on"
            }
        )

        self.assertEqual(response.status_code, 403)

        self.contract.refresh_from_db()
        self.assertEqual(self.contract.status, "Sent")
        self.assertFalse(
            DigitalSignature.objects.filter(
                contract=self.contract
            ).exists()
        )

    def test_expired_contract_cannot_be_signed(self):
        self.contract.valid_until = timezone.localdate() - timedelta(days=1)
        self.contract.save(update_fields=["valid_until"])

        self.client.login(
            username="contract_client",
            password="TestPass123!"
        )

        response = self.client.post(
            reverse("contract_detail", args=[self.contract.id]),
            {
                "signer_full_name": "Test Client",
                "typed_signature": "Test Client",
                "accept_terms": "on"
            }
        )

        self.assertEqual(response.status_code, 403)
        self.contract.refresh_from_db()
        self.assertEqual(self.contract.status, "Sent")

    def test_draft_contract_cannot_be_signed(self):
        draft = self.create_contract(self.client_user, "Draft")

        self.client.login(
            username="contract_client",
            password="TestPass123!"
        )

        response = self.client.post(
            reverse("contract_detail", args=[draft.id]),
            {
                "signer_full_name": "Test Client",
                "typed_signature": "Test Client",
                "accept_terms": "on"
            }
        )

        self.assertEqual(response.status_code, 403)
        draft.refresh_from_db()
        self.assertEqual(draft.status, "Draft")

    def test_contract_cannot_be_signed_twice(self):
        self.client.login(
            username="contract_client",
            password="TestPass123!"
        )

        self.client.post(
            reverse("contract_detail", args=[self.contract.id]),
            {
                "signer_full_name": "Test Client",
                "typed_signature": "Test Client",
                "accept_terms": "on"
            }
        )

        response = self.client.post(
            reverse("contract_detail", args=[self.contract.id]),
            {
                "signer_full_name": "Test Client",
                "typed_signature": "Test Client",
                "accept_terms": "on"
            }
        )

        self.assertEqual(response.status_code, 403)
        self.assertEqual(
            DigitalSignature.objects.filter(
                contract=self.contract
            ).count(),
            1
        )
