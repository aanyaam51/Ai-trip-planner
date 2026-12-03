import os
import tempfile
import io
from contextlib import redirect_stdout
import trip_planner as tp


def run_tests():
    # Test 1: Normal case (Budget 10000, 3 days, heritage)
    recs = tp.recommend(10000, 3, 'heritage')
    assert recs[0]['destination'][0] == 'Agra'
    assert recs[0]['cost'] == 5250
    assert round(recs[0]['score'], 1) == 79.0

    # Test 2: Boundary 1-day stay (stay == 0)
    jaipur = tp.DESTINATIONS[0]
    b1 = tp.estimate(jaipur, 1)
    assert b1['stay'] == 0
    assert sum(b1.values()) == 2100

    # Test 3: Insufficient budget
    assert tp.recommend(2000, 3, 'beach') == []

    # Test 4: Messy string normalization & OOP inheritance check
    scored = tp.ScoredTrip(jaipur, 3, 10000, '  HERITAGE  ')
    assert scored.name == 'Jaipur'
    assert scored.cost == 5700
    assert round(scored.score, 1) == 77.2

    # Test 5: Itinerary length beyond 3 places
    plan = tp.itinerary(jaipur, 4)
    assert len(plan) == 4
    assert plan[3] == 'Day 4: Flexible sightseeing / rest'

    # Test 6: Full menu save and retrieve flow
    with tempfile.TemporaryDirectory() as tmpdir:
        orig = os.getcwd()
        os.chdir(tmpdir)
        try:
            inputs = iter(['1', 'abc', '-5', '10000', '0', '15', '3', 'invalid', 'HERITAGE', '1', 'y', '2', '3'])
            tp.input = lambda prompt='': next(inputs)
            buf = io.StringIO()
            with redirect_stdout(buf):
                tp.main()
            out = buf.getvalue()
            assert 'Agra | Rs 5250 | Score 79.0/100' in out
            assert 'Trip saved successfully.' in out
            assert 'Agra | 3 days | Rs 5250' in out
        finally:
            os.chdir(orig)

    print('All 6 tests passed successfully!')


if __name__ == '__main__':
    run_tests()
