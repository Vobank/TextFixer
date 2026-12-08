"""Smoke tests for the modules that import without Windows, a display or an API key."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ["TEXTFIXER_UI_LANG"] = "en"

from textfixer import config, i18n, languages  # noqa: E402  (env var must be set first)


def test_word_script():
    assert languages.word_script("hello") == "lat"
    assert languages.word_script("привет") == "cyr"
    assert languages.word_script("привet") is None  # mixed scripts


def test_base_letter_strips_diacritics():
    assert languages.base_letter("é") == "e"
    assert languages.base_letter("ł") == "l"
    assert languages.base_letter("ё") == "е"
    assert languages.base_letter("a") == "a"


def test_i18n_languages_have_only_known_keys():
    en = set(i18n.STRINGS["en"])
    for lang, table in i18n.STRINGS.items():
        assert set(table) <= en, (lang, set(table) - en)


def test_t_formats_and_falls_back_to_key():
    assert i18n.t("no-such-key") == "no-such-key"
    assert "timeout" in i18n.t("ai_error", err="timeout")


def test_default_config_is_json_serializable_and_has_no_key():
    json.dumps(config.DEFAULT_CONFIG)
    assert config.DEFAULT_CONFIG["api_key"] == ""
