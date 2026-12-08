# -*- coding: utf-8 -*-
"""
hv_android.py - the HV Android tester line in every new reel description (P472).

Operator 2026-12-08: HV for Android is in Google Play closed testing and needs 12 testers for
14 days before production. Every new post asks for testers with the two links:
  1) the Google Group  https://groups.google.com/g/hadithverifier-testers
  2) the opt-in page   https://play.google.com/apps/testing/com.hadithverifier.app
The line goes straight after the Al-Mudarris line (or after the 🔍 HV line if there is none).

All platforms (operator 2026-12-08): Instagram/Facebook/TikTok do not make caption links
clickable, but viewers can copy them, so the line goes there too.
WHEN HV GOES TO PRODUCTION: replace the line with the public store link
https://play.google.com/store/apps/details?id=com.hadithverifier.app and update the test.
"""
GROUP = 'https://groups.google.com/g/hadithverifier-testers'
OPTIN = 'https://play.google.com/apps/testing/com.hadithverifier.app'
MARK = 'com.hadithverifier.app'
HV_PREFIX = u'\U0001F50D'

LINE = {
    'en': u'📱 HV for Android is in testing — become a tester: join %s then %s' % (GROUP, OPTIN),
    'ru': u'📱 HV для Android на тесте — станьте тестировщиком: группа %s, затем %s' % (GROUP, OPTIN),
    'uz': u'📱 HV Android учун синовда — тестчи бўлинг: гуруҳ %s, кейин %s' % (GROUP, OPTIN),
    'tj': u'📱 HV барои Android дар санҷиш аст — санҷанда шавед: гурӯҳ %s, баъд %s' % (GROUP, OPTIN),
}
ENABLED = {'telegram': True, 'youtube': True, 'instagram': True, 'tiktok': True}


def line_for(platform, lang):
    return LINE[lang] if ENABLED.get(platform) else ''


def insert(text, line):
    """After the Al-Mudarris line if present, else after the first 🔍 line; once only."""
    if not line or MARK in text:
        return text
    lines = text.split('\n')
    for i, l in enumerate(lines):
        if 'al-mudarris.com' in l:
            return '\n'.join(lines[:i + 1] + [line] + lines[i + 1:])
    for i, l in enumerate(lines):
        if l.startswith(HV_PREFIX):
            return '\n'.join(lines[:i + 1] + [line] + lines[i + 1:])
    raise ValueError('no 🔍 hadithverifier line to put the Android tester line after')


def apply(text, platform, lang):
    return insert(text, line_for(platform, lang))
