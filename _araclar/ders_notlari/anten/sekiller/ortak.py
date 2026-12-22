"""Anten serisi şekilleri: PLL serisinin çizim yardımcılarını kullanır, çıktıyı anten/img'ye yazar."""
import importlib.util, pathlib
_k = pathlib.Path(__file__).resolve()
_s = importlib.util.spec_from_file_location('ortak_pll', _k.parents[2] / 'pll/sekiller/ortak.py'); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
_m.IMG = _k.parents[4] / 'ders-notlari/anten/img'
globals().update({k: v for k, v in vars(_m).items() if not k.startswith('__')})
