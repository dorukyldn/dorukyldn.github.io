"""Bölüm 8 ortak hesapları: sayısal ve karma PLL'in gürültüsü (kapalı biçim, sayısal integral, çevrim çevrim benzetim).
Örnek: fR 40 MHz, N 32, çıkış 1,28 GHz, VCO -118 dBc/Hz @ 1 MHz, fz = fu/10. Zaman hatası giriş ve çıkışta saniye cinsinden aynıdır."""
import numpy as np
FR, N = 40e6, 32; FO = FR*N; Tr = 1/FR; W0 = 2*np.pi*FO; KVN = 10**-11.8*1e12      # KVN: iki yanlı faz gürültüsü k/f^2


def w(fu, oran=10): return 2*np.pi*fu, 2*np.pi*fu/oran
def s_tdc(d, fu, oran=10): a, z = w(fu, oran); return d*np.sqrt((a + z)/24/FR)
def s_tdc_i(d, fu, oran=10): a, z = w(fu, oran); return d*np.sqrt(z/24/FR)          # yalnız integral yolu
def s_bir(fu, k=KVN): return np.sqrt(np.pi*k/fu)/W0                                  # 1/f^2 gürültüsü (VCO ya da DAC basamağı)
def s_dac(df, fu): return s_bir(fu, df**2/12/FR)
def s_ref(sr, fu, oran=10): a, z = w(fu, oran); return sr*np.sqrt((a + z)/2/FR)


def dsm(df, fs, L, fu=1e6, fp=None, oran=10):
    """df Hz basamaklı DAC, fs'de çalışan L. derece gürültü biçimlendirme (L=0 düz atma), fp kutbu -> çıkış titremesi."""
    f = np.logspace(2, np.log10(fs/2), 60000); s = 2j*np.pi*f; a, z = w(fu, oran)
    S = df**2/12/fs*(2*np.sin(np.pi*f/fs))**(2*L)*np.sinc(f/fs)**2/f**2/abs(1 + a*(s + z)/s**2)**2
    if fp: S /= 1 + (f/fp)**2
    return np.sqrt(2*np.trapezoid(S, f))/W0


def benz(d, fu=1e6, tur='sayisal', orta=True, sr=1e-12, n=40000, kol=48, oran=10, tohum=1, s0=1.04e-12):
    """Çevrim çevrim benzetim, `kol` bağımsız kopya. tur: ideal | sayisal | karma | birbit. orta: sıfır kodu olan (ölü bölgeli) nicemleyici."""
    r = np.random.default_rng(tohum); a, z = w(fu, oran); t = np.zeros(kol); I = np.zeros(kol); sv = 2*np.pi*np.sqrt(KVN*Tr)/W0; ac = 0; m = 0
    for i in range(n):
        e = t + sr*r.standard_normal(kol)
        q = e if tur == 'ideal' else (np.sign(e)*s0*np.sqrt(np.pi/2) if tur == 'birbit' else d*(np.round(e/d) if orta else np.floor(e/d) + .5))
        p = q if tur == 'sayisal' else e
        I += a*z*Tr*Tr*q; t = t - a*Tr*p - I + sv*r.standard_normal(kol)
        if i > n//4: ac += (t**2).mean(); m += 1
    return np.sqrt(ac/m)


if __name__ == '__main__':
    fs = lambda x: round(float(x)*1e15); print('VCO', fs(s_bir(1e6)), 'ref 1ps', fs(s_ref(1e-12, 1e6)))
    for d in (20e-12, 5e-12, 1e-12):
        a = s_tdc(d, 1.)**2; b = s_bir(1.)**2; fo = np.sqrt(b/a); print('TDC', d, 'sayısal', fs(s_tdc(d, 1e6)), 'integral', fs(s_tdc_i(d, 1e6)), 'en iyi bant', fo, fs(np.sqrt(2*np.sqrt(a*b))))
        t0 = np.sqrt(s_tdc(d, 1e6)**2 + s_bir(1e6)**2 + s_ref(1e-12, 1e6)**2); print('  doğrusal toplam', fs(t0), 'benzetim ölü bölgeli', fs(benz(d)), 'kenarda', fs(benz(d, orta=False)), 'karma', fs(benz(d, tur='karma')), fs(benz(d, tur='karma', orta=False)))
    print('ideal', fs(benz(1, tur='ideal')), 'birbit', fs(benz(1, tur='birbit')))
    for df in (5e5, 1e5, 1e4): print('DAC', df, fs(s_dac(df, 1e6)))
    print('VCO -10 dB için LSB', np.sqrt(KVN*.1*12*FR))
    for ad, df, f, L in (('10 bit', 5e5, FR, 0), ('5 bit at', 16e6, FR, 0), ('5b dsm1 40M', 16e6, FR, 1), ('5b dsm2 40M', 16e6, FR, 2), ('5b dsm1 640M', 16e6, FO/2, 1), ('5b dsm2 640M', 16e6, FO/2, 2), ('5b dsm2 160M', 16e6, FO/8, 2)): print(ad, fs(dsm(df, f, L)), 'kutup 10 MHz', fs(dsm(df, f, L, fp=1e7)))
