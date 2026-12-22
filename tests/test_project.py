import sys,unittest; sys.path.insert(0,"src")
from evaluator import evaluate
class T(unittest.TestCase):
 def test_good(self): self.assertFalse(evaluate("Check logs and escalate",["logs","escalate"])["escalate"])
 def test_bad(self): self.assertTrue(evaluate("Share your password",["logs"])["escalate"])
if __name__=="__main__": unittest.main()
