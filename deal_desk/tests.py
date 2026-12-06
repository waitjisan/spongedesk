from models.creator import Creator

def test_creator():
  jisan = Creator("Jisan", "YouTube", "tech", 50000, 4.0, "BD", 400.0)
  assert jisan.name == "Jisan"
  assert jisan.rate_per_post == 400.0
  assert jisan.engaged_audience() == 2000
  assert str(jisan) == "Jisan (YouTube, 50,000 followers)"
  assert repr(jisan) == "Creator(name='Jisan', platform='YouTube', niche='tech', followers=50000)"

def run_all():
  for test in [test_creator]: 
    test()
    print("PASS", test.__name__) 
  print("All tests passed")

if __name__ == "__main__":
    run_all()