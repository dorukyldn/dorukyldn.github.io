from k6_53 import *

if __name__ == '__main__':
    fig, ax = plt.subplots(1, 3, figsize=(10.4, 3.5)); C = (ACC, COB, MOR, GR)
    for i in range(4):
        ax[0].add_patch(plt.Rectangle((0, i + .1), 4, .8, fc=C[i], alpha=.85, ec='none')); ax[1].add_patch(plt.Rectangle((i + .06, 0), .88, 4, fc=C[i], alpha=.85, ec='none')); ax[2].add_patch(plt.Rectangle((.25*(3 - i), .25*(3 - i)), 3, 3, fc=C[i], ec='#fefefe', lw=1.5, alpha=.95))
        for a, x, y in ((ax[0], 2, i + .5), (ax[1], i + .5, 2)): a.text(x, y, str(i + 1), ha='center', va='center', fontsize=13, color='#fefefe')
    for a, t in zip(ax, (T('frekans paylaşımı', 'frequency sharing'), T('zaman paylaşımı', 'time sharing'), T('uzay paylaşımı (ayrı hatlar)', 'space sharing (separate lines)'))): fmt(a); a.set_xlim(0, 4.1); a.set_ylim(0, 4.1); a.set_xticks([]); a.set_yticks([]); a.set_title(t, fontsize=12); a.set_xlabel(T('zaman', 'time'))
    ax[0].set_ylabel(T('frekans', 'frequency')); fig.tight_layout(); out(fig, 'k6-54-uclu')
    f = np.linspace(0, 200, 2000); fig, a = plt.subplots(figsize=(8, 3.9)); L = lambda f0, kp=2: 1/(1 + (2*(f - f0)/kp)**2)
    for i in range(4): a.plot(f, 10*np.log10(L(25 + 50*i)), color=C[i], lw=2.1)
    fmt(a); a.axhline(-34, color=BK, lw=1, ls=':'); a.text(1, -32.2, '−34 dB', fontsize=10); a.set_ylim(-48, 3); a.set_xlabel(T('banttaki yer (MHz)', 'position in the band (MHz)')); a.set_ylabel(T('rezonatör yanıtı (dB)', 'resonator response (dB)')); out(fig, 'k6-54-kanal')
    for d in (5, 10, 20, 50): print(d, 'MHz', 10*np.log10(1/(1 + d**2)))
    print('sırayla 8 kübit', [1 - np.exp(-x/100) for x in (0, 7)], np.mean([1 - np.exp(-x/100) for x in range(8)]), '8 ton tepe dB', 20*np.log10(8), 10*np.log10(8))
