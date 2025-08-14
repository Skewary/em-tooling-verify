import pytest

def test_doppler_estimation():
    import numpy as np
    from scipy import signal
    t=np.linspace(0,1,100); x=np.exp(1j*2*np.pi*5*t); f=np.angle(x[1:]*np.conj(x[:-1])); assert len(f)==99
