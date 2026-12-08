import unittest
from adaptive_pacing import boundaries

class Pacing(unittest.TestCase):
    def test_short(self):
        self.assertEqual(list(boundaries(dict(narration='Je vérifie. Je conclus.'))),[(2,.55),(4,.55)])
    def test_question(self):
        self.assertEqual(list(boundaries(dict(narration='ما الجملة الاسمية؟'))),[(3,1.05)])
    def test_formula(self):
        self.assertEqual(list(boundaries(dict(narration='M. Ali donne 2.25 unités.'))),[(5,.55)])
    def test_complex(self):
        self.assertEqual(list(boundaries(dict(narration='Je vérifie.',kind='verification'))),[(2,.85)])
    def test_override(self):
        self.assertEqual(list(boundaries(dict(narration='Je lis. Ensuite.',beats=[dict(text='Je lis.',pauseAfter=1.3),dict(text='Ensuite.')])))[0],(2,1.3))
    def test_vocab(self):
        self.assertEqual(list(boundaries(dict(narration='Pre. Mier.',kind='pronunciation'))),[(2,.55)])
if __name__=='__main__': unittest.main()
