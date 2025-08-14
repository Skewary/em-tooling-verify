# EM Tooling Verify

Scaffold to check that common electromagnetic and geospatial Python tools are
installed and minimally usable. It bundles a verification script and tiny
smoke tests suitable for local runs or CI pipelines.

## Installation

```bash
python -m pip install -r requirements.txt
# optional extras
sudo apt install gnuradio   # gnuradio 需通过系统包管理器安装
python -m pip install -r requirements-optional.txt || true
```

## Verification

Run the single script to import packages and execute small smoke tests:

```bash
python verify_tools.py
```

## Tests

Execute the minimal pytest suite:

```bash
pytest -q
```

Or use the Makefile shortcuts:

```bash
make install      # install core requirements
make optional     # attempt optional packages
make verify       # run verify_tools.py
make test         # run pytest
```

## Project layout

```
.
├── Makefile
├── requirements.txt
├── requirements-optional.txt
├── tests/
│   ├── data_acquisition/
│   ├── preprocessing/
│   └── ... (more feature folders)
└── verify_tools.py
```

## 功能覆盖验证

以下八类常见的电磁与信号处理功能都可以通过 Python 实现，表中列出的工具均拥有 Python API 或绑定：

1. **数据获取与解析**：GNU Radio、SoapySDR、UHD、SigMF、SciPy.io、HDF5 等库提供 IQ 数据采集、回放与多种文件格式解析，并能解码 AIS、ADS-B、LTE、WiFi 等协议以及触发式采集。
2. **预处理与清理**：NumPy、SciPy.signal、cuSignal、GNU Radio 等支持归一化、滤波去噪、时频对齐与多通道分离。
3. **特征提取与变换**：SciPy.signal、dsatools、cuSignal、PyWavelets 等可提取时域、频域、时频及高阶统计特征，并分析调制特征。
4. **信号分类与识别**：scikit-learn、PyTorch、TensorFlow 以及 GNU Radio 模块可实现调制识别、信号类别分类与雷达体制识别。
5. **干扰检测与抑制**：SciPy.signal、dsatools、cuSignal、pyargus 等提供干扰类型检测、自适应干扰抑制及空域滤波能力。
6. **参数估计与目标分析**：SciPy.signal、dsatools、pyargus 等支持多普勒、时延、到达方向及雷达截面积估计。
7. **数据存储与索引**：SQLite、Pandas、Parquet、DuckDB、HDF5、Zarr 等用于元数据管理、频谱索引与信号片段归档。
8. **可视化与报告**：matplotlib、plotly、seaborn、scikit-dsp-comm 及 pandas+jinja2 能绘制频谱/瀑布图、星座图、时频热力图并生成分析报告。

> 以上验证确认所有功能均有 Python 实现，但部分库可能需要额外系统依赖或 GPU 支持。

