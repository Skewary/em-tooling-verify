import pytest

def test_frequency_domain_features():
    import numpy as np
    from scipy import signal
    x=np.random.randn(64); f,Pxx=signal.welch(x); assert len(f)==len(Pxx)
