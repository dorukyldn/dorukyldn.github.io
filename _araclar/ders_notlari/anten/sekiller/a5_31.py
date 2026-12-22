"""A5-31 şekilleri: kompakt parazitik düzenler."""
from ortak import *
if __name__ == '__main__':
    P = '#9db4ff'; fig, a = canvas(10.8, 3.3, 138, 42); W = lambda x, y, r, t1, t2, c: a.add_patch(plt.matplotlib.patches.Wedge((x, y), r, t1, t2, fc=c, ec='none')); r = lambda x, y, w, h, c: a.add_patch(plt.Rectangle((x, y), w, h, fc=c, ec='none')); K = lambda x, y, w, h: a.add_patch(plt.Rectangle((x, y), w, h, fc=BK, ec='none'))
    W(16.4, 14, 13, 90, 180, COB); W(17.6, 14, 13, 0, 90, P); K(3.4, 12.7, 13, 1.3); K(17.6, 12.7, 13, 1.3); dot(a, 13.2, 17.5, ACC); txt(a, 17, 6, T('iki 90° dilim', 'two 90° sectors'), fs=11.5)
    r(41, 14, 10, 16, COB); r(52, 14, 10, 16, P); K(41, 21, 1.4, 2); K(60.6, 21, 1.4, 2); dot(a, 44.6, 22, ACC); txt(a, 51.5, 6, T('uçta tek pim', 'single end posts'), fs=11.5)
    r(73, 12, 24, 20, P); r(77, 16, 16, 12, '#fefefe'); r(78, 17, 14, 10, COB); K(78, 20.8, 1.4, 2.4); dot(a, 81.6, 22, ACC); txt(a, 85, 6, T('halka içinde yama', 'patch in a ring'), fs=11.5)
    for i, (c, w) in enumerate(((P, 4), (COB, 6), (P, 8))): x = 107 + i*10; r(x, 12, 9, 20, c); r(x + 3, 16.5, 6.1, 11, '#fefefe'); K(x + .2, 30.7, w, 1.3)
    dot(a, 118.5, 28.8, ACC); txt(a, 121.5, 6, T('üç C yama', 'three C patches'), fs=11.5); out(fig, 'a5-31-duzen', False)
