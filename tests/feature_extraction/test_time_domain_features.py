import pytest

def test_time_domain_features():
    import numpy as np
    x=np.array([1,-1,1,-1]); rms=np.sqrt(np.mean(x**2)); assert rms>0
