from models.creator import Creator
from models.brand import Brand

def test_creator():
  jisan = Creator("Jisan", "YouTube", "tech", 50000, 4.0, "BD", 400.0)
  assert jisan.name == "Jisan"
  assert jisan.rate_per_post == 400.0
  assert jisan.engaged_audience() == 2000
  assert str(jisan) == "Jisan (YouTube, 50,000 followers)"
  assert repr(jisan) == "Creator(name='Jisan', platform='YouTube', niche='tech', followers=50000)"

def test_brand():
  brand = Brand("ShieldVPN", "tech", ["YouTube", "Instagram"], 1000.0, ["BD", "IN"], 25000)
  assert brand.min_followers == 25000
  assert brand.platforms == ["YouTube", "Instagram"]
  assert repr(brand) == "Brand(name='ShieldVPN', niche='tech', budget=1000.0)"
  other = Brand("Other", "gaming", [], 500.0, [])
  assert other.min_followers == 10000 

def run_all():
  """Put any function in the [] to test any function (no bracket)"""
  for test in [test_creator, test_brand]: 
    test()
    print("PASS", test.__name__) 
  print("All tests passed")

if __name__ == "__main__":
    run_all()