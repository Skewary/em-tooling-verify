import pytest

def test_iq_normalization():
    import numpy as np
    x=np.array([1,2]); norm=x/np.max(np.abs(x)); assert np.isclose(np.max(np.abs(norm)),1.0)
