import re, sys, collections, pathlib
import sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '../pestpp_users_manual_edited.md')
lines = P.read_text(encoding='utf-8').split('\n')
stems = ['optimi','minimi','maximi','regulari','parameteri','reali','recogni','summari','characteri','lineari','penali',
         'paralleli','normali','initiali','randomi','locali','factori','conceptuali','speciali','visuali','standardi',
         'generali','emphasi','utili','organi','finali','stabili','categori','synchroni','customi','prioriti','centrali',
         'globali','memori','idealiz'.rstrip('z'),'discreti','serializ'.rstrip('z'),'authori','sensiti','vectori','personali',
         'equali','familiari','symboli','digiti','mobili','capitali','legitimi','tokeni','neutrali','individuali','materiali',
         'moderni','visualiz'.rstrip('z'),'subsidi','itemi','aggregiz'.rstrip('z') ]
stems = sorted(set(s for s in stems if s), key=len, reverse=True)
rx_iz = re.compile(r'\b(' + '|'.join(stems) + r')z(ation|ations|e|es|ed|ing|er|ers|able|ability)\b', re.I)
def iz(m):
    s = m.group(1) + 's' + m.group(2)
    t = m.group(0)
    return s
simple = {
 'behavior':'behaviour','behaviors':'behaviours','behavioral':'behavioural','neighbor':'neighbour','neighbors':'neighbours',
 'neighborhood':'neighbourhood','neighborhoods':'neighbourhoods','neighboring':'neighbouring','favor':'favour','favors':'favours',
 'favored':'favoured','honor':'honour','honors':'honours','honored':'honoured','color':'colour','colors':'colours','colored':'coloured',
 'modeling':'modelling','modeled':'modelled','modeler':'modeller','modelers':'modellers','labeled':'labelled','labeling':'labelling',
 'canceled':'cancelled','traveling':'travelling','center':'centre','centers':'centres','centered':'centred','centering':'centring',
 'fulfill':'fulfil','catalog':'catalogue','dialog':'dialogue','gray':'grey','analyze':'analyse','analyzes':'analyses','analyzed':'analysed',
 'analyzing':'analysing','analyzer':'analyser','flavor':'flavour','skeptical':'sceptical','judgment':'judgement','defense':'defence',
 'artifact':'artefact','artifacts':'artefacts','aluminum':'aluminium','meters':'metres','liter':'litre','liters':'litres'}
rx_simple = re.compile(r'\b(' + '|'.join(simple) + r')\b', re.I)
def cased(src, dst):
    if src.isupper() and len(src) > 1: return dst.upper()
    if src[0].isupper(): return dst[0].upper() + dst[1:]
    return dst
def conv(text, log):
    def f1(m):
        out = iz(m)
        out = cased(m.group(0), out) if m.group(0)[0].isupper() else out
        # preserve original capitalisation of first letter only
        out = m.group(0)[0] + out[1:]
        log[(m.group(0).lower(), out.lower())] += 1
        return out
    def f2(m):
        out = cased(m.group(0), simple[m.group(0).lower()])
        log[(m.group(0).lower(), out.lower())] += 1
        return out
    text = rx_iz.sub(f1, text)
    text = rx_simple.sub(f2, text)
    return text
url = re.compile(r'(https?://\S+|<a id=[^>]*>|\]\([^)]*\))')
log = collections.Counter()
in_fence = False
out = []
refs_start = next(i for i, l in enumerate(lines) if l.startswith("# <a id='s18'"))
toc_start = next(i for i, l in enumerate(lines) if l.startswith('# Table of Contents'))
toc_end = next(i for i, l in enumerate(lines) if l.startswith("# <a id='s5'"))
for i, l in enumerate(lines):
    if l.strip().startswith('```'):
        in_fence = not in_fence
    if in_fence or i >= refs_start or toc_start <= i < toc_end or l.rstrip().endswith('<br>') or l.lstrip().startswith('<th>') and '<br>' in l:
        out.append(l); continue
    parts = url.split(l)
    parts = [p if (k % 2) else conv(p, log) for k, p in enumerate(parts)]
    out.append(''.join(parts))
P.write_text('\n'.join(out), encoding='utf-8')
for (a, b), n in sorted(log.items(), key=lambda x: -x[1]):
    print(f'{n:4d} {a} -> {b}')
print('total', sum(log.values()))
