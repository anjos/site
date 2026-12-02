# SPDX-FileCopyrightText: Copyright © 2026 Idiap Research Institute <contact@idiap.ch>
#
# SPDX-License-Identifier: BSD-3-Clause
"""Every page needs its own meta description. See AGENTS.md, "Discoverability"."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import validate_content as vc  # noqa: E402


def test_check_descriptions_accepts_summary_or_description(tmp_path, monkeypatch):
    monkeypatch.setattr(vc, "ROOT", tmp_path)
    monkeypatch.setattr(vc, "CONTENT", tmp_path / "content")
    (tmp_path / "content" / "projects").mkdir(parents=True)
    (tmp_path / "content" / "_index.md").write_text('---\ndescription: "x"\n---\n')
    (tmp_path / "content" / "projects" / "a.md").write_text('---\nsummary: "y"\n---\n')
    (tmp_path / "content" / "bare.md").write_text('---\ntitle: "Bare"\n---\nbody\n')
    errors = []
    vc.check_descriptions(errors)
    assert len(errors) == 1
    assert "content/bare.md" in errors[0]
