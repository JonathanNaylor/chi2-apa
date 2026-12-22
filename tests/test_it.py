from chi2_apa import chi2_apa
import pytest
def test_2x3():
    r=chi2_apa([[30,20,25],[25,30,20]]); assert r.df==2 and r.n==150; assert abs(r.chi2-(2*2.5**2/27.5+2*5**2/25+2*2.5**2/22.5))<1e-9; assert r.assumption_ok
def test_2x2(): assert chi2_apa([[30,10],[10,30]]).text=="\u03c7\u00b2(1, N = 80) = 20.00, p < .001, \u03c6 = .50"
def test_low(): assert not chi2_apa([[1,2],[3,1]]).assumption_ok
def test_bad():
    with pytest.raises(ValueError): chi2_apa([[1,2]])
