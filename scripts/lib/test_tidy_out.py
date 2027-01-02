"""P373: scripts/tidy-out.py must keep the files of a set being prepared.

On 2026-11-06 the #2734 set close ran tidy-out --apply while #2581 was between its
drafts and its narration: set-2581.json, caption-2581.json and the four drafts went
to out/_archive/misc as 'not read by any tool', and narrate-reel.py then refused to
run ('no draft'). A set has no work/ folder until its narration is recorded.
"""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('tidy_out', os.path.join(HERE, '..', 'tidy-out.py'))
to = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(to)


def test_a_set_file_for_an_unpublished_number_is_in_preparation():
    names = ['set-2581.json', 'draft-muslim-2581-en.txt', 'caption-2581.json', 'set-2734.json']
    assert to.in_preparation(names, known={'2734'}) == {'2581'}


def test_other_files_do_not_make_a_set():
    names = ['caption-9999.json', 'draft-muslim-9999-en.txt', 'set-notes.json', 'set-12a.json']
    assert to.in_preparation(names, known=set()) == set()


def test_the_drafts_of_a_set_in_preparation_stay():
    to.UNPUBLISHED.clear()
    to.UNPUBLISHED.update(to.in_preparation(['set-2581.json'], known=set()))
    try:
        for name in ('set-2581.json', 'caption-2581.json', 'draft-muslim-2581-ru.txt'):
            dest, why = to.classify(name, known=set())
            assert dest is None, (name, dest, why)
    finally:
        to.UNPUBLISHED.clear()


def test_covers_and_platform_texts_stay_with_an_unpublished_set_and_move_with_a_published_one():
    # P374: cover-<n>-<lang>.jpg and platform-<n>.md belong to the set - they stay at the
    # top of out/ until it is published (not 'deliverables', not 'not read by any tool').
    to.UNPUBLISHED.clear()
    to.UNPUBLISHED.add('223')
    try:
        for name in ('cover-223-uz.jpg', 'cover-223-tj.jpg', 'platform-223.md'):
            dest, why = to.classify(name, known={'2581'})
            assert dest is None, (name, dest, why)
        dest, _ = to.classify('cover-2581-uz.jpg', known={'2581'})
        assert dest.replace('\\', '/') == '_archive/sets/2581'
    finally:
        to.UNPUBLISHED.clear()


def test_one_offs_of_a_set_in_work_stay_until_it_is_published():
    # P378: tidy-out at #6114's close archived #6405's Kling runner and its open logs
    to.UNPUBLISHED.clear()
    to.UNPUBLISHED.add('6405')
    try:
        assert to.classify('run-b6405-kling.ps1', set())[0] is None
        assert to.classify('b6405-foam-kling.log', set())[0] is None
        assert to.classify('kling-6405-draft.md', set())[0] is None
        assert to.classify('run-b6114-kling.ps1', {'6114'})[0] == os.path.join('_archive', 'sets', '6114')
    finally:
        to.UNPUBLISHED.clear()


def test_refs_a_used_still_stays_and_an_unused_one_moves_after_publishing():
    # P444: out/refs held 1248 files, 274 of them used by a scene
    used = {'b6019-doors-1.jpg'}
    assert to.classify_ref('b6019-doors-1.jpg', used, set())[0] is None
    assert to.classify_ref('b6019-doors-2.jpg', used, set())[0] == os.path.join('refs', '_unused')


def test_refs_alternates_of_a_set_in_work_stay():
    assert to.classify_ref('b6019-doors-2.jpg', set(), {'6019'})[0] is None


def test_refs_logs_go_to_the_log_archive_and_other_files_stay():
    assert to.classify_ref('b6019-doors.log', set(), set())[0] == os.path.join('_archive', 'logs', 'refs')
    assert to.classify_ref('x.done', set(), set())[0] == os.path.join('_archive', 'logs', 'refs')
    assert to.classify_ref('notes.txt', set(), set())[0] is None


def test_p531_a_folder_goes_to_its_set_and_tool_folders_stay():
    known, slugs = {'2449', '6015', '91'}, {'hv-five-nights', 'hv-rajab-fake', 'bukhari-2449'}
    assert to.classify_dir('publish-js-2449', known, slugs, 0)[:2] == ('set', '2449')
    assert to.classify_dir('prev6015', known, slugs, 0)[:2] == ('set', '6015')
    assert to.classify_dir('m91-frames', known, slugs, 0)[:2] == ('set', '91')
    assert to.classify_dir('hv5-frames-en', known, slugs, 0)[:2] == ('slug', 'hv-five-nights')
    assert to.classify_dir('hv-rajab-fake-frames-uz', known, slugs, 0)[:2] == ('slug', 'hv-rajab-fake')
    for name in ('backgrounds', 'refs', 'work', 'published', 'talking', 'views', 'source-cache'):
        assert to.classify_dir(name, known, slugs, 999)[0] == 'keep'
    assert to.classify_dir('tmpf', known, slugs, 30)[0] == 'archive'
    assert to.classify_dir('tmpf', known, slugs, 0)[0] == 'keep'


def test_p531_the_folder_of_a_set_in_work_stays_and_a_date_is_not_a_number():
    to.UNPUBLISHED.clear()
    to.UNPUBLISHED.add('2100')
    try:
        assert to.classify_dir('publish-js-2100', {'2449'}, set(), 30)[0] == 'keep'
    finally:
        to.UNPUBLISHED.clear()
    assert to.set_number('sol-audit-2026-11-03', {'2026', '11', '03'}) is None


def test_p531_old_unrecognised_files_leave_the_top():
    assert to.classify('k4.done', set(), 0)[0] is None
    assert to.classify('k4.done', set(), 30)[0] == os.path.join('_archive', 'misc')
    assert to.classify('source-queries.txt', set(), 99)[0] is None
    assert to.classify('source-queries-river.txt', set(), 99)[0] == os.path.join('_archive', 'misc')


def test_p531_the_chosen_still_of_a_code_motion_scene_is_used(tmp_path):
    d = tmp_path / 'assets' / 'still-prompts'
    d.mkdir(parents=True)
    (d / 'b2072-mail-still.json').write_text('{"chosen": 2}', encoding='utf-8')
    (d / 'b2072-bench-still.json').write_text('{"chosen": null}', encoding='utf-8')
    assert to.used_refs(str(tmp_path)) == {'b2072-mail-2.jpg'}


def test_p531_a_name_taken_in_the_archive_gets_a_date(tmp_path):
    src, taken = tmp_path / 'push.log', tmp_path / 'a' / 'push.log'
    taken.parent.mkdir()
    src.write_text('new'); taken.write_text('old')
    os.utime(str(src), (1798675200, 1798675200))
    got = to.free_name(str(taken), str(src))
    assert os.path.basename(got).startswith('push-2026') and not os.path.exists(got)
    assert to.free_name(str(tmp_path / 'b.log'), str(src)) == str(tmp_path / 'b.log')


def test_the_recent_comment_digests_stay_at_the_top_of_out():
    # 2027-01-01: the tidy moved every out/comments-<date>.json to _archive/misc as
    # 'not read by any tool'. The daily comment digest compares its new collection with
    # the previous one of those files, so archiving them makes the whole backlog look
    # new again. Recent ones stay; old ones may go.
    to.UNPUBLISHED.clear()
    dest, why = to.classify('comments-2027-01-01.json', known=set(), age_days=0)
    assert dest is None, (dest, why)
    dest, why = to.classify('comments-2026-12-31.json', known={'2581'}, age_days=1)
    assert dest is None, (dest, why)
    dest, why = to.classify('comments-2026-11-01.json', known=set(), age_days=61)
    assert dest.replace('\\', '/') == '_archive/misc', (dest, why)


def test_p543_an_hv_slug_that_ends_in_a_number_is_not_a_set_number():
    slugs = {'hv-rajab-27', 'hv-rajab-fake', 'hv-five-nights'}
    for name in ('hv-rajab-27-frames-en', 'caption-hv-rajab-27-en-tg-video.txt', 'publish-hv-rajab-27.json', 'set-hv-rajab-27.json'):
        assert to.hv_slug(name, slugs) == 'hv-rajab-27'
    assert to.hv_slug('hv-rajab-fake-frames-uz', slugs) == 'hv-rajab-fake'
    assert to.hv_slug('hv-five-page.html', slugs) == 'hv-five-nights'
    assert to.hv_slug('hv-rajab-page.html', slugs) is None       # two shorts share the prefix
    assert to.hv_slug('caption-hv-rajab-275.txt', slugs) is None
