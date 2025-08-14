import pytest

def test_radar_cross_section():
    import numpy as np
    rcs=4*np.pi*(1**2); assert rcs>0
