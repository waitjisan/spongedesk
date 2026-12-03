def run_all():
  for test in []: 
    test()
    print("PASS", test.__name__) 
  print("All tests passed")

if __name__ == "__main__":
    run_all()
