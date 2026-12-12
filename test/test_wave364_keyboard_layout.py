import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
INDEX = (ROOT / "templates/index.html").read_text(encoding="utf-8")
GROUP = (ROOT / "templates/group.html").read_text(encoding="utf-8")

def test_chat_area_shrinks_by_keyboard_reserve():
    assert "body.chat-page.mkb-open main.chat-main" in INDEX
    assert "var(--mkb-reserve,0px)" in INDEX
    assert 'setProperty("--mkb-reserve"' in INDEX
    assert 'classList.add("mkb-open")' in INDEX
    assert 'classList.remove("mkb-open")' in INDEX

def test_composer_just_above_keyboard_same_width():
    assert 'wrap.style.bottom=(kh+4)+"px"' in INDEX
    assert "#mkb-q,body.chat-page .mkb-open-wrap{width:min(700px,98vw)" in INDEX
    assert "calc(100vw - 284px)" in INDEX

def test_open_scrolls_last_answer_into_view_and_typing_refits():
    assert "sc.scrollTop=sc.scrollHeight" in INDEX
    assert 'ta.addEventListener("input"' in INDEX
    assert "place(true)" in INDEX

def test_group_keyboard_reserves_space_too():
    assert "body.mkb-open{padding-bottom:var(--mkb-reserve,0px)" in GROUP
    assert 'setProperty("--mkb-reserve"' in GROUP
