"""Opt-in integration test using the ModelMT synthetic fixture from suite #139.

Run explicitly with pytest and the sources in the receiving report. The
offline suite governance tests do not import member scientific packages.
"""

import modelmt.experimental as model
import molsysmt as msm
import pytest
import recorda
from modelmt import boltz
from modelmt.exceptions import EvidenceError
from test_model_cases import _stage_archive


@pytest.mark.parametrize(
    "open_prediction",
    [model.open_prediction, boltz.open_prediction],
    ids=["experimental", "boltz"],
)
def test_delegated_session(tmp_path, monkeypatch, open_prediction):
    """Both public entry points must return the reader's own operation."""
    private = tmp_path / "private"
    monkeypatch.setenv("RECORDA_JOURNAL_DIR", str(private))
    manifest, pin = _stage_archive(tmp_path, monkeypatch)
    reader = msm.build.load_structure_prediction
    calls = []

    def count(*args, **kwargs):
        calls.append(None)
        answer = reader(*args, **kwargs)
        calls[-1] = answer
        return answer

    monkeypatch.setattr(msm.build, "load_structure_prediction", count)

    def invoke(**options):
        before = len(calls)
        result = open_prediction(manifest, manifest_sha256=pin, **options)
        assert len(calls) == before + 1
        if options.get("return_recorda"):
            assert result[1] is calls[-1][1]
        return result

    plain = invoke()
    assert not private.exists()
    with pytest.raises(EvidenceError, match="booleans"):
        invoke(return_recorda=1)
    assert len(calls) == 1

    # Two unrelated reads bracket a caller-owned operation and its descendants.
    path = tmp_path / "nested.jsonl"
    with recorda.session("caller", path=path) as session:
        first = invoke()
        with recorda.call("suite.parent", return_recorda=True) as parent:
            native, child = invoke(return_recorda=True)
        last = invoke()
    assert parent.record.session_id == child.session_id == session.id
    assert recorda.inspect_operation(path, parent.operation_id) == parent.record
    assert recorda.inspect_operation(path, child.operation_id) == child
    events = parent.record.operations
    assert events[1]["id"] == child.operation_id
    assert events[1]["parent_id"] == parent.operation_id
    assert events[1:] == child.operations
    name = "molsysmt.build.load_structure_prediction"
    assert events[1]["name"] == name
    assert sum(event["name"] == name for event in events) == 1
    facts = events[1]["outputs"]["structure_prediction"]
    assert facts["mode"] == "offline_read" and facts["manifest_sha256"] == pin
    assert facts["externally_pinned"] is True and facts["n_requested"] == 4
    assert facts["counts"] == {"missing": 1, "invalid": 1, "valid": 2}
    assert facts["reasons"] == {"missing_mmcif": 1, "invalid_ptm": 1}

    hidden = tmp_path / "hidden.jsonl"
    policy = recorda.CapturePolicy(inputs=False, parameters=False, outputs=False)
    with recorda.session("caller", path=hidden, capture_policy=policy):
        masked, view = invoke(return_recorda=True)
    assert view.operation_id and view.operations
    assert recorda.inspect_operation(hidden, view.operation_id) == view
    contents = hidden.read_text(encoding="utf-8")
    assert pin not in contents and str(manifest) not in contents
    for operation in view.operations:
        for key in ("inputs", "parameters", "outputs"):
            assert operation["capture"][key] == "omitted_by_policy"

    filtered = tmp_path / "filtered.jsonl"
    with recorda.session(
        "caller",
        path=filtered,
        capture_policy=recorda.CapturePolicy(profiles=["unrelated"]),
    ):
        excluded, view = invoke(return_recorda=True)
    assert view.status == "excluded_by_policy"
    assert view.operation_id is None and not view.operations
    assert pin not in filtered.read_text(encoding="utf-8")
    assert not private.exists()
    for result in (first, native, last, masked, excluded):
        assert result.result_id == plain.result_id
        assert result.outcomes == plain.outcomes


def test_successful_read_with_no_usable_slots(tmp_path, monkeypatch):
    """The reader can succeed while all four requested results are missing."""
    manifest, pin = _stage_archive(tmp_path, monkeypatch, empty=True)
    plain = model.open_prediction(manifest, manifest_sha256=pin)
    path = tmp_path / "empty.jsonl"
    with recorda.session("caller", path=path):
        received, view = boltz.open_prediction(
            manifest, manifest_sha256=pin, return_recorda=True
        )
    assert received.result_id == plain.result_id
    assert received.outcomes == plain.outcomes
    assert not received.candidates
    assert [row.status for row in received.outcomes] == ["missing"] * 4
    reopened = recorda.inspect_operation(path, view.operation_id)
    assert reopened == view and reopened.status == "succeeded"
    operation = reopened.operations[0]
    assert operation["name"] == "molsysmt.build.load_structure_prediction"
    facts = operation["outputs"]["structure_prediction"]
    assert facts["manifest_sha256"] == pin and facts["mode"] == "offline_read"
    assert facts["externally_pinned"] is True and facts["n_requested"] == 4
    assert facts["counts"] == {"missing": 4}
    assert facts["reasons"] == {"missing_mmcif": 4}
