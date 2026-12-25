"""P511: Cyrillic words in lint-content.py must not carry Latin letters."""
import io
import os
import re


def test_lint_patterns_have_no_mixed_script_words():
    path = os.path.join(os.path.dirname(__file__), '..', 'lint-content.py')
    text = io.open(path, encoding='utf-8').read()
    text = re.sub(r'\\[bBdDsSwWntr]', ' ', text)
    mixed = [w for w in re.findall(r'[^\W\d_]+', text)
             if re.search('[\u0400-\u04ff]', w) and re.search('[A-Za-z]', w)]
    assert mixed == []
