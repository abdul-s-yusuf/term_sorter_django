from __future__ import annotations

from typing import Literal

SortKey = Literal["newest", "oldest", "az", "za", "short", "long"]
SortLabel = Literal["Newest first", "Oldest first", "A → Z", "Z → A", "Shortest", "Longest"]

SORT_OPTIONS: dict[SortKey, tuple[SortLabel, tuple[str, ...]]] = {
    "newest": ("Newest first", ("-created_at", "-id")),
    "oldest": ("Oldest first", ("created_at", "id")),
    "az": ("A → Z", ("lower_text", "id")),
    "za": ("Z → A", ("-lower_text", "id")),
    "short": ("Shortest", ("text_len", "lower_text", "id")),
    "long": ("Longest", ("-text_len", "lower_text", "id")),
}
