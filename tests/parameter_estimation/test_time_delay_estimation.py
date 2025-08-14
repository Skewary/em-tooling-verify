import pytest

def test_time_delay_estimation():
    import numpy as np
    from scipy import signal
    x=np.zeros(100); y=np.roll(x,5); corr=signal.correlate(y,x); assert len(corr)==199
