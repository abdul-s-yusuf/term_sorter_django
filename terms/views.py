from __future__ import annotations

from typing import cast

from django.db.models.functions import Length, Lower
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import TermForm
from .models import Term
from .sort_options import SORT_OPTIONS, SortKey


def index(request: HttpRequest) -> HttpResponse:
    sort_key_raw = (request.GET.get("sort") or "newest").lower()
    if sort_key_raw not in SORT_OPTIONS:
        sort_key: SortKey = "newest"
    else:
        sort_key = cast(SortKey, sort_key_raw)

    form = TermForm()

    if request.method == "POST":
        form = TermForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(f"{reverse('terms:index')}?sort={sort_key}")

    qs = Term.objects.all()

    # Add computed fields for length and case-insensitive sorting
    qs = qs.annotate(
        text_len=Length("text"),
        lower_text=Lower("text"),
    )

    order_by = SORT_OPTIONS[sort_key][1]
    qs = qs.order_by(*order_by)

    context = {
        "form": form,
        "terms": qs,
        "sort_key": sort_key,
        "sort_options": [(k, v[0]) for k, v in SORT_OPTIONS.items()],
    }
    return render(request, "terms/index.html", context)
