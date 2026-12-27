import math
from src.generate_data import generate
from src.metrics import csat, detractor_themes, nps, nps_margin

def test_nps_boundaries():
    assert nps([9, 10, 7, 8, 6, 0]) == 0
    assert nps([10, 9]) == 100
    assert nps([6, 0]) == -100

def test_csat():
    assert csat([5, 4, 3, 1]) == 50

def test_empty_and_margin():
    assert math.isnan(nps([]))
    assert nps_margin([10, 10]) == 0

def test_data_and_themes():
    df = generate(200)
    assert len(df) == 200 and df.nps_score.between(0, 10).all()
    assert detractor_themes(df).between(0, 100).all()
