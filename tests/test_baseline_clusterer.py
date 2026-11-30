import importlib.util
from fractions import Fraction as F
from pathlib import Path

import pytest

SCRIPT = Path('benchpacks/product-offer-matching/scripts/baseline-clusterer.py')


def load_baseline():
    spec = importlib.util.spec_from_file_location('baseline', SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def labels(values):
    return dict(zip('abcd', values))


@pytest.mark.parametrize('pred,gold,bp,br,bf,pf', [
    ('xxyy', 'aabb', F(1), F(1), F(1), F(1)),
    ('xxxx', 'aabb', F(1, 2), F(1), F(2, 3), F(1, 2)),
    ('wxyz', 'aabb', F(1), F(1, 2), F(2, 3), F(0)),
    ('xxyy', 'aaab', F(3, 4), F(2, 3), F(12, 17), F(2, 5)),
    ('wxyz', 'abcd', F(1), F(1), F(1), F(0)),
])
def test_independent_partition_fractions(pred, gold, bp, br, bf, pf):
    mod = load_baseline()
    expected = dict(bp=bp, br=br, bf=bf, pf=pf)
    result = mod.score(labels(pred), labels(gold))
    assert {key: result[key] for key in expected} == pytest.approx({key: float(value) for key, value in expected.items()})
    renamed = mod.score({oid: 'pred-' + value for oid, value in labels(pred).items()},
                        {oid: 'gold-' + value for oid, value in labels(gold).items()})
    assert renamed == result
    assert result['npred'] == len(set(pred)) and result['ngold'] == len(set(gold))


def partition(pred):
    return {frozenset(oid for oid, label in pred.items() if label == cluster) for cluster in pred.values()}


def row(oid, title, brand=' Brand ', category='cat'):
    return dict(offer_id=oid, title=title, brand=brand, category_label=category)


def test_transitive_partition_and_block_threshold_boundaries():
    mod = load_baseline()
    rows = [row('a', 'aa bb'), row('b', 'aa bb cc', brand='brand'), row('c', 'bb cc'),
            row('d', 'aa bb', category='other'), row('e', ''), row('f', '')]
    tok = {r['offer_id']: mod.toks(r['title']) for r in rows}
    assert mod.jaccard(tok['a'], tok['c']) == pytest.approx(float(F(1, 3)))
    expected = {frozenset('abc'), frozenset('d'), frozenset('e'), frozenset('f')}
    for ordering in [rows, rows[::-1], rows[2:] + rows[:2]]:
        pred, comparisons, blocks, largest = mod.cluster(ordering, tok, 2/3)
        assert partition(pred) == expected
        assert (comparisons, blocks, largest) == (10, 2, 5)
    assert len(partition(mod.cluster(rows, tok, 2/3 + 1e-9)[0])) == len(rows)
    assert mod.jaccard(frozenset(), frozenset()) == 0


def test_empty_csv_cluster_and_metrics(tmp_path):
    mod = load_baseline()
    path = tmp_path / 'empty.csv'
    path.write_text('offer_id,title,brand,category_label,cluster_id\n')
    rows, tok = mod.load(path)
    assert mod.cluster(rows, tok, .5) == ({}, 0, 0, 0)
    assert mod.score({}, {}) == dict(bp=0, br=0, bf=0, pf=0, npred=0, ngold=0)


def test_duplicate_offer_ids_are_rejected_before_union():
    rows = [row('a', 'one'), row('a', 'two')]
    with pytest.raises(ValueError, match='duplicate offer'):
        load_baseline().cluster(rows, {}, .5)


def test_positive_threshold_skips_disjoint_titles(monkeypatch):
    mod = load_baseline()
    rows = [row(str(i), f'unique{i}') for i in range(1000)]
    tok = {r['offer_id']: mod.toks(r['title']) for r in rows}
    monkeypatch.setattr(mod, 'jaccard', lambda *args: pytest.fail('disjoint pair evaluated'))
    pred, comparisons, blocks, largest = mod.cluster(rows, tok, .3)
    assert len(set(pred.values())) == len(rows)
    assert (comparisons, blocks, largest) == (499500, 1, 1000)


@pytest.mark.parametrize('threshold', [0, .3, .5, 2/3, .7])
def test_candidate_partitions_match_exhaustive_pairs(threshold):
    from itertools import combinations

    mod = load_baseline()
    rows = [row(str(i), title) for i, title in enumerate([
        'a', '', 'rare rare shared', 'rare shared bridge', 'shared bridge',
        'shared shared', 'rare', 'disjoint',
    ])]
    tok = {r['offer_id']: mod.toks(r['title']) for r in rows}
    expected = {oid: oid for oid in tok}
    for left, right in combinations(tok, 2):
        a, b = tok[left], tok[right]
        similarity = len(a & b) / len(a | b) if a or b else 0
        if similarity >= threshold:
            old = expected[left]
            expected = {oid: expected[right] if label == old else label for oid, label in expected.items()}
    assert partition(mod.cluster(rows, tok, threshold)[0]) == partition(expected)


def test_cli_reuses_sweep_similarities_and_retains_first_best_threshold(monkeypatch, capsys):
    import sys
    from types import SimpleNamespace

    mod = load_baseline()
    rows = [dict(row(oid, title), cluster_id=oid)
            for oid, title in [('a', 'aa'), ('b', 'aa bb'), ('c', 'cc'), ('d', '')]]
    tok = {r['offer_id']: mod.toks(r['title']) for r in rows}
    thresholds = (.3, .4, .5, .6, .7)
    expected = [partition(mod.cluster(rows, tok, thr)[0]) for thr in thresholds]
    assert expected[0] != expected[-1]
    similarities, observed, children = [], [], []
    jaccard, score = mod.jaccard, mod.score

    def similarity(a, b):
        similarities.append((a, b))
        return jaccard(a, b)

    def record_score(pred, gold):
        observed.append(partition(pred))
        return score(pred, gold)

    def measure(args, **kwargs):
        children.append(args)
        return SimpleNamespace(stdout='MEASURE_ELAPSED 1.0\n')

    monkeypatch.setattr(sys, 'argv', [str(SCRIPT)])
    monkeypatch.setattr(mod, 'load', lambda _: (rows, tok))
    monkeypatch.setattr(mod, 'jaccard', similarity)
    monkeypatch.setattr(mod, 'score', record_score)
    monkeypatch.setattr(mod.subprocess, 'run', measure)
    monkeypatch.setattr(mod, '_rss_mb', lambda _: 1)
    mod.main()
    assert observed == expected
    assert [args[-2:] for args in children] == [['--measure', '0.6']]
    out = capsys.readouterr().out
    assert 'best threshold = 0.6' in out
    assert 'possible within-block pairs: 6' in out
    assert 'similarities evaluated: 1' in out
    assert similarities == [(tok['a'], tok['b'])]
