import groups

def test_allowed_reactions():
    assert "👍" in groups.ALLOWED_REACTIONS
    ok, err = groups.toggle_reaction(999999, 1, 1, "💣")
    assert not ok

def test_non_member_cannot_react():
    ok, err = groups.toggle_reaction(999999, 424242, 1, "👍")
    assert not ok
