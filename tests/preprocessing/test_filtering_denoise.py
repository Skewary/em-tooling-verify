import pytest

def test_filtering_denoise():
    import numpy as np
    from scipy import signal
    b,a=signal.butter(2,0.5); x=np.random.randn(10); y=signal.lfilter(b,a,x); assert len(y)==len(x)
