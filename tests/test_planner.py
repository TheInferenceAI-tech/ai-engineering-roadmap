import copy
import json
from pathlib import Path
import unittest
from study_plan import validate,make_plan

STAGES=json.loads((Path(__file__).resolve().parents[1]/'curriculum.json').read_text())['lessons']

class PlannerContracts(unittest.TestCase):
    def test_conserves_hours_and_weekly_bounds(self):
        for budget in [1,3,6,12,40]:
            plan=make_plan(STAGES,budget)
            self.assertEqual(sum(item['hours'] for week in plan for item in week),sum(stage['hours'] for stage in STAGES))
            for week in plan:
                self.assertLessEqual(sum(item['hours'] for item in week),budget)
                self.assertTrue(all(item['hours']>0 for item in week))

    def test_stage_order_and_input_immutability(self):
        original=copy.deepcopy(STAGES)
        plan=make_plan(STAGES,7)
        sequence=[item['stage'] for week in plan for item in week]
        compressed=[item for i,item in enumerate(sequence) if i==0 or item!=sequence[i-1]]
        self.assertEqual(compressed,[stage['id'] for stage in STAGES])
        self.assertEqual(STAGES,original)

    def test_bad_weekly_budget(self):
        for value in [0,-1,41,True,1.5]:
            with self.assertRaises(ValueError):
                make_plan(STAGES,value)

    def test_rejects_forward_dependency(self):
        bad=copy.deepcopy(STAGES)
        bad[0]['requires']=['08']
        with self.assertRaises(ValueError):
            validate(bad)

    def test_rejects_duplicate_stage(self):
        with self.assertRaises(ValueError):
            validate(STAGES+[STAGES[0]])

    def test_rejects_bad_hours(self):
        for hours in [0,-1,True,1.5,1001]:
            bad=copy.deepcopy(STAGES)
            bad[0]['hours']=hours
            with self.assertRaises(ValueError):
                validate(bad)

    def test_single_stage_exact_fit(self):
        plan=make_plan([{'id':'a','title':'Example','hours':4,'requires':[]}],2)
        self.assertEqual([sum(item['hours'] for item in week) for week in plan],[2,2])

    def test_empty_manifest_rejected(self):
        with self.assertRaises(ValueError):
            validate([])
