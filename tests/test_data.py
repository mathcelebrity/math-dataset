import copy,json,os,sys,unittest
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R+'/scripts'); import validate
class T(unittest.TestCase):
    def setUp(s): s.o=json.load(open(R+'/data/latest/aggregate.json'))
    def bad(s,f,prev=None): o=copy.deepcopy(s.o); f(o); s.assertTrue(validate.check(o,prev))
    def test_published_file(s): s.assertEqual(validate.check(s.o),[])
    def test_same_day_again(s): s.assertEqual(validate.check(s.o,s.o),[])
    def test_new_field(s): s.bad(lambda o:o.update(rows=[1]))
    def test_growth(s): s.bad(lambda o:o['records'].update(added_7_days=o['records']['total']+1))
    def test_small_group(s): s.bad(lambda o:o['subjects'].append({'name':'x','records':20}))
    def test_not_rounded(s): s.bad(lambda o:o['subjects'][0].update(records=o['subjects'][0]['records']+1))
    def test_subject_sum(s): s.bad(lambda o:o['subjects'].pop(0))
    def test_zero_for_unknown(s): s.bad(lambda o:o['not_measured']['difficulty'].update(value=0))
    def test_missing_day(s): s.bad(lambda o:o['daily'].pop(3))
    def test_private_data(s): s.bad(lambda o:o['calculators_top'][0].update(name='a.b@example.com'))
    def test_older_date(s): p=copy.deepcopy(s.o); p['snapshot_date']='2999-01-01'; s.assertTrue(validate.check(s.o,p))
    def test_sudden_drop(s): p=copy.deepcopy(s.o); p['records']['total']*=2; s.assertTrue(validate.check(s.o,p))
    def test_test_counts(s):
        if s.o['verification']: s.bad(lambda o:o['verification'].update(passed=1))
    def test_history(s):
        L=open(R+'/data/history/total_records.csv').read().split('\n'); s.assertEqual((L[0],L[-1]),('date,total_records','')); D=[l.split(',') for l in L[1:-1]]
        s.assertTrue(D and all(len(d)==2 and d[1].isdigit() for d in D)); s.assertEqual([d[0] for d in D],sorted({d[0] for d in D}))
if __name__=='__main__': unittest.main()
