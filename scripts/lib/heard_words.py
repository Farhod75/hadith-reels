"""P518: did the voice say our word, or another one? Reads Scribe's words; no network."""
import io
import json
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def load(lang, repo=REPO):
    with io.open(os.path.join(repo, 'tts', 'heard-words.json'), encoding='utf-8') as fh:
        return json.load(fh).get(lang, [])


def problems(text, heard, rules):
    """text: what we sent to the voice; heard: Scribe's transcript of it. One line per failed word."""
    out = []
    for r in rules:
        want = len(re.findall(r'(?<!\w)%s(?!\w)' % re.escape(r['word']), text, re.IGNORECASE))
        if not want:
            continue
        good, bad = heard.count(r['good']), heard.count(r['bad'])
        if bad or good < want:
            out.append('%s: %d in the text, heard right %d, heard wrong %d (%s)' % (r['word'], want, good, bad, r['note']))
    return out
