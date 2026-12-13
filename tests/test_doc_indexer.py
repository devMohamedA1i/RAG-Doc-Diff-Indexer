from rag_doc_diff_indexer import diff_manifests, scan_directory, sync


def test_scan_and_diff(tmp_path):
    (tmp_path / "a.txt").write_text("one")
    (tmp_path / "b.txt").write_text("two")
    first = scan_directory(tmp_path)
    assert set(first) == {"a.txt", "b.txt"}
    (tmp_path / "a.txt").write_text("changed")
    (tmp_path / "c.txt").write_text("new")
    (tmp_path / "b.txt").unlink()
    second = scan_directory(tmp_path)
    delta = diff_manifests(first, second)
    assert delta["added"] == ["c.txt"]
    assert delta["deleted"] == ["b.txt"]
    assert delta["updated"] == ["a.txt"]


def test_sync(tmp_path):
    (tmp_path / "a.txt").write_text("x")
    manifest = tmp_path / "manifest.json"
    result = sync(tmp_path, manifest)
    assert result["delta"]["added"] == ["a.txt"]
    again = sync(tmp_path, manifest)
    assert again["delta"]["unchanged"] == ["a.txt"]


def test_cli(tmp_path, capsys):
    from rag_doc_diff_indexer.cli import main

    (tmp_path / "a.txt").write_text("x")
    assert main(["scan", str(tmp_path)]) == 0
    assert "a.txt" in capsys.readouterr().out
