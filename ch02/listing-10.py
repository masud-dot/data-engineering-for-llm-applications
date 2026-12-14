@pytest.mark.chapter(2)
def test_a_valid_claim_passes() -> None:
    assert ClaimRecord.model_validate(ROW).region == "north"


@pytest.mark.chapter(2)
@pytest.mark.parametrize(
    "change",
    [
        {"region": ""},  # what the January release sent
        {"region": None},
        {"updated_at": datetime(2027, 1, 11, 9, 30)},  # no zone
        {"note": ""},
        {"deleted_at": datetime(2027, 1, 12, tzinfo=UTC)},
    ],
)
def test_broken_claims_fail_loudly(
    change: dict[str, object],
) -> None:
    with pytest.raises(ValidationError):
        ClaimRecord.model_validate(ROW | change)


@pytest.mark.chapter(2)
def test_one_bad_row_stops_the_batch() -> None:
    rows = [ROW, ROW | {"claim_id": "CLM-00043", "region": ""}]
    with pytest.raises(ContractError, match="CLM-00043 region"):
        require(ClaimRecord, rows, "claim_id")
