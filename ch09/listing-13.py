@pytest.mark.chapter(9)
def test_an_edit_reembeds_only_its_chunk(
    landed: Settings, capsys: pytest.CaptureFixture[str]
) -> None:
    through(landed, "e1")
    page = landed.data_dir / "landing" / GUIDE
    html = page.read_text() + "<p>Revised in March.</p>"
    page.write_text(html)
    through(landed, "e2")
    out = capsys.readouterr().out.splitlines()
    assert out[-1] == WANT


@pytest.mark.chapter(9)
def test_a_new_model_means_a_reembed(
    landed: Settings, monkeypatch: pytest.MonkeyPatch
) -> None:
    through(landed, "e1")
    with connect(landed.dsn) as conn:
        apply_staged(conn, "e1")  # publish, as Chapter 10 will
    monkeypatch.setattr(FakeEmbedder, "revision", "2")
    with pytest.raises(RuntimeError, match="needs a re-embed"):
        through(landed, "e2")
    with connect(landed.dsn) as conn:
        assert reembed(conn, FakeEmbedder()) == 41
    assert models(landed) == {"fake-hash-384@2"}
    with connect(landed.dsn) as conn:
        with pytest.raises(
            RuntimeError, match="the index uses"
        ):
            apply_staged(conn, "e1")  # old vectors stay out
