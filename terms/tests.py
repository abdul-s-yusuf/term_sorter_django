from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .forms import TermForm
from .models import Term


class TermTests(TestCase):
    def test_term_str_and_ordering(self):
        now = timezone.now()
        older = Term.objects.create(text="older", created_at=now - timedelta(minutes=5))
        newer = Term.objects.create(text="newer", created_at=now)
        self.assertEqual(str(newer), "newer")
        terms = list(Term.objects.all())
        self.assertEqual(terms[0], newer)
        self.assertEqual(terms[1], older)

    def test_form_strips_and_blocks_duplicates(self):
        Term.objects.create(text="Hello")
        form = TermForm(data={"text": "  hello  "})
        self.assertFalse(form.is_valid())
        self.assertIn("That term already exists.", form.errors["text"])

        form_fresh = TermForm(data={"text": " world "})
        self.assertTrue(form_fresh.is_valid())
        saved = form_fresh.save()
        self.assertEqual(saved.text, "world")

    def test_index_sorting_az(self):
        Term.objects.create(text="beta")
        Term.objects.create(text="alpha")
        response = self.client.get(reverse("terms:index") + "?sort=az")
        terms = list(response.context["terms"])
        self.assertEqual([t.text for t in terms], ["alpha", "beta"])

    def test_index_sorting_az_is_case_insensitive(self):
        Term.objects.create(text="Banana")
        Term.objects.create(text="apple")
        Term.objects.create(text="Apricot")
        response = self.client.get(reverse("terms:index") + "?sort=az")
        terms = list(response.context["terms"])
        self.assertEqual([t.text for t in terms], ["apple", "Apricot", "Banana"])

    def test_post_redirect_preserves_sort(self):
        url = reverse("terms:index")
        response = self.client.post(f"{url}?sort=za", data={"text": "apple"})
        self.assertRedirects(response, f"{url}?sort=za")
        self.assertTrue(Term.objects.filter(text="apple").exists())
