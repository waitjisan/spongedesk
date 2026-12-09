from models.creator import Creator
from models.brand import Brand
from tools.matcher import score_match
from tools.matcher import rank_creators
from tools.quote import Quote
from tools.simulator import simulate_campaign
from storage import save_creators, load_creators
import os

def make_data():
  """For making test data"""
  creators = [
    Creator("Jisan", "YouTube", "tech", 50000, 4.0, "BD", 400.0),
    Creator("Priya", "TikTok", "fashion", 120000, 6.5, "IN", 900.0),
    Creator("Tanvir", "YouTube", "gaming", 80000, 5.0, "BD", 600.0),
    Creator("Farah", "Instagram", "tech", 20000, 7.5, "BD", 250.0),
    Creator("Kenji", "YouTube", "tech", 200000, 3.0, "JP", 1500.0),
 ]
  brand = Brand("ShieldVPN", "tech", ["YouTube", "Instagram"], 1000.0, ["BD", "IN"], 25000)
  return creators, brand

def test_creator():
  """For the creator.py"""
  jisan = Creator("Jisan", "YouTube", "tech", 50000, 4.0, "BD", 400.0)
  assert jisan.name == "Jisan"
  assert jisan.rate_per_post == 400.0
  assert jisan.engaged_audience() == 2000
  assert str(jisan) == "Jisan (YouTube, 50,000 followers)"
  assert repr(jisan) == "Creator(name='Jisan', platform='YouTube', niche='tech', followers=50000)"

def test_brand():
  """For the brand.py"""
  brand = Brand("ShieldVPN", "tech", ["YouTube", "Instagram"], 1000.0, ["BD", "IN"], 25000)
  assert brand.min_followers == 25000
  assert brand.platforms == ["YouTube", "Instagram"]
  assert repr(brand) == "Brand(name='ShieldVPN', niche='tech', budget=1000.0)"
  other = Brand("Other", "gaming", [], 500.0, [])
  assert other.min_followers == 10000 

def test_score_match():
  """For the score_match function in matcher.py"""
  creators, brand = make_data()
  jisan, priya, tanvir, farah, kenji = creators
  score, reasons = score_match(jisan, brand)
  assert score == 100
  assert len(reasons) == 5
  assert reasons[0] == "+40 niche match (tech)"
  assert score_match(priya, brand)[0] == 40
  assert score_match(tanvir, brand)[0] == 60
  assert score_match(farah, brand)[0] == 85
  assert "+0 audience too small (20,000 followers)" in score_match(farah, brand)[1]
  assert score_match(kenji, brand)[0] == 75
  assert "+0 rate over budget ($1500)" in score_match(kenji, brand)[1]

def test_rank_creators():
  """For the rank_creators function in matcher.py"""
  creators, brand = make_data()
  ranked = rank_creators(creators, brand)
  assert [item[1].name for item in ranked] == ["Jisan", "Farah", "Kenji", "Tanvir", "Priya"]
  assert [item[0] for item in ranked] == [100, 85, 75, 60, 40]
  assert creators[0].name == "Jisan"

def test_quote():
  creators, brand = make_data()
  jisan = creators[0]
  q = Quote(jisan, posts=2)
  q.add_on("Usage rights", 100.0)
  q.add_discount(10)
  q.add_discount(5)
  assert q.subtotal() == 900.0
  assert q.total() == 769.5
  assert q.spongesor_fee() == 76.95
  assert q.creator_payout() == 692.55
  text = str(q)
  assert "Total: $769.50" in text
  assert "Discounts: 10%, 5%" in text
  plain = Quote(jisan)
  assert plain.total() == 400.0
  assert "Discounts" not in str(plain)
  assert Quote(jisan).add_ons == []

def test_simulator():
  creators, brand = make_data()
  jisan = creators[0]
  a = simulate_campaign(jisan, 769.5, 50.0, runs=1000, seed=42)
  b = simulate_campaign(jisan, 769.5, 50.0, runs=1000, seed=42)
  assert a == b 
  assert a["runs"] == 1000
  assert a["worst"] <= a["average"] <= a["best"]
  assert 0 <= a["chance_profitable"] <= 100
  assert a["worst"] == -603.17
  assert a["average"] == -68.19
  assert a["best"] == 1192.27
  assert a["chance_profitable"] == 35.8

def test_storage():
  creators, brand = make_data()
  save_creators(creators, "test_creators.txt")
  loaded = load_creators("test_creators.txt")
  assert len(loaded) == 5
  assert loaded[0].name == "Jisan"
  assert loaded[0].followers == 50000
  assert loaded[0].engagement == 4.0
  assert loaded[4].rate_per_post == 1500.0
  assert str(loaded[1]) == str(creators[1])
  assert load_creators("does_not_exist.txt") == []

def run_all():
  """Put any function in the [] to test any function (no bracket)"""
  for test in [test_creator,
               test_brand, 
               test_score_match, 
               test_rank_creators,
               test_quote,
               test_simulator,
               test_storage]: 
    test()
    print("PASS", test.__name__) 
  print("All tests passed")

if __name__ == "__main__":
    run_all()
    os.remove("test_creators.txt")