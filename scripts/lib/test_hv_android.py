# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import hv_android as ha

BASE = u"Title\n\n📖 Sahih Muslim #1\n🔍 Verify: hadithverifier.com\n📖 Free Arabic lessons: https://al-mudarris.com/?x=1\n\n#hadith"

def test_after_al_mudarris():
    out = ha.apply(BASE, 'telegram', 'en').split('\n')
    i = [k for k, l in enumerate(out) if 'al-mudarris.com' in l][0]
    assert out[i + 1] == ha.LINE['en']

def test_after_hv_when_no_al_mudarris():
    t = u"T\n🔍 Verify: hadithverifier.com\n\n#h"
    assert ha.apply(t, 'youtube', 'ru').split('\n')[2] == ha.LINE['ru']

def test_once_only():
    once = ha.apply(BASE, 'telegram', 'uz')
    assert ha.apply(once, 'telegram', 'uz') == once

def test_on_everywhere():
    for p in ('telegram', 'youtube', 'instagram', 'tiktok'):
        assert ha.LINE['tj'] in ha.apply(BASE, p, 'tj')

def test_both_links_every_lang():
    for l in ('en', 'ru', 'uz', 'tj'):
        assert ha.GROUP in ha.LINE[l] and ha.OPTIN in ha.LINE[l]
