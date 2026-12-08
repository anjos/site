# SPDX-FileCopyrightText: Copyright © 2026 Idiap Research Institute <contact@idiap.ch>
#
# SPDX-License-Identifier: BSD-3-Clause
"""Every page needs its own meta description, and every cover its alt text. See
AGENTS.md, "Discoverability"."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import validate_content as vc  # noqa: E402


def test_check_descriptions_accepts_summary_or_description(tmp_path, monkeypatch):
    monkeypatch.setattr(vc, "ROOT", tmp_path)
    monkeypatch.setattr(vc, "CONTENT", tmp_path / "content")
    (tmp_path / "content" / "projects").mkdir(parents=True)
    (tmp_path / "content" / "_index.md").write_text(
        '---\ndescription: "A description long enough to pass"\n---\n'
    )
    (tmp_path / "content" / "projects" / "a.md").write_text(
        '---\nsummary: "A summary long enough to pass the check"\n---\n'
    )
    (tmp_path / "content" / "bare.md").write_text('---\ntitle: "Bare"\n---\nbody\n')
    errors = []
    vc.check_descriptions(errors)
    assert len(errors) == 1
    assert "content/bare.md" in errors[0]


def test_check_cover_alts_requires_alt_with_cover(tmp_path, monkeypatch):
    monkeypatch.setattr(vc, "ROOT", tmp_path)
    monkeypatch.setattr(vc, "CONTENT", tmp_path / "content")
    (tmp_path / "content").mkdir()
    (tmp_path / "content" / "ok.md").write_text(
        '---\ncover: "images/covers/a.jpg"\ncover_alt: "A retina"\n---\n'
    )
    (tmp_path / "content" / "none.md").write_text('---\ntitle: "No cover"\n---\n')
    (tmp_path / "content" / "bad.md").write_text(
        '---\ncover: "images/covers/b.jpg"\n---\n'
    )
    errors = []
    vc.check_cover_alts(errors)
    assert len(errors) == 1
    assert "content/bad.md" in errors[0]


def test_check_descriptions_enforces_length(tmp_path, monkeypatch):
    monkeypatch.setattr(vc, "ROOT", tmp_path)
    monkeypatch.setattr(vc, "CONTENT", tmp_path / "content")
    (tmp_path / "content").mkdir()
    long = "x" * (vc.META_MAX + 1)
    (tmp_path / "content" / "long.md").write_text(f'---\nsummary: "{long}"\n---\n')
    (tmp_path / "content" / "short.md").write_text('---\ndescription: "tiny"\n---\n')
    (tmp_path / "content" / "fixed.md").write_text(
        f'---\ndescription: "{"y" * 100}"\nsummary: "{long}"\n---\n'
    )
    errors = []
    vc.check_descriptions(errors)
    assert sorted(e.split(":")[0] for e in errors) == [
        "content/long.md",
        "content/short.md",
    ]
