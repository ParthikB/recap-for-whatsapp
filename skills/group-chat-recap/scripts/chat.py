#!/usr/bin/env python3
"""Read a WhatsApp export (.zip or .txt; iPhone or Android) and report on it.

  chat.py CHAT years                          messages per year, dates covered, members
  chat.py CHAT odd                            entries treated as system notices, to check by eye
  chat.py CHAT dump YEAR OUT.txt              compact copy of one year, for reading in full
  chat.py CHAT find YEAR REGEX [--who NAME]   exact messages with their dates
  chat.py CHAT stats YEAR OUT.json [--word label=regex ...]
  chat.py CHAT check YEAR PAGES.html          look up every quote in curly quotes
Options before the command: --names names.json  maps names in the export to display names
                            --date-order dmy|mdy|ymd  overrides the automatic guess
"""
import argparse, collections, datetime as dt, html, json, math, re, statistics, sys, zipfile
C = collections.Counter
MARKS = '\u200e\u200f\ufeff'
STAMP = r'(\d{1,4})[/.\-](\d{1,2})[/.\-](\d{1,4}),? (\d{1,2})[:.](\d\d)(?:[:.](\d\d))?\s*([AaPp]\.?\s?[Mm]\.?)?'
IPHONE = re.compile(rf'^[{MARKS}]*\[{STAMP}\] (.*)$')
ANDROID = re.compile(rf'^[{MARKS}]*{STAMP} - (.*)$')
EDITED = re.compile('\u200e?<This message was edited>')
# On iPhone, WhatsApp starts its own text with an invisible mark. These are the ones a person sent.
SENT = re.compile(r'^\u200e(?:<attached|POLL|Location|.*(?:omitted|document))', re.I | re.S)
NOTICE = re.compile(r'^(?:This message was deleted\.?|You deleted this message\.?|null|Missed (?:voice|video) call.*|Messages and calls are end-to-end encrypted.*)$|wanted to talk, ', re.S)
MEDIA = re.compile(r'^\u200e?(?:<attached.*?(photo|video|audio|sticker|gif)|(image|video note|video|audio|sticker|gif|contact card|document) omitted|<Media omitted>|\S+\.(?:jpg|jpeg|png|webp|mp4|opus|m4a|pdf|vcf) \(file attached\))', re.I)
LAUGH = '😂🤣😅😆😹'
URL = re.compile(r'https?://\S+')
MENTION = re.compile('@\u2068([^\u2069]*)\u2069')

def read_text(path):
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            txt = [n for n in z.namelist() if n.lower().endswith('.txt') and '__MACOSX' not in n]
            if not txt: sys.exit('No .txt chat inside this zip.')
            return z.read(max(txt, key=lambda n: z.getinfo(n).file_size)).decode('utf-8-sig', 'replace')
    return open(path, encoding='utf-8-sig', errors='replace', newline='').read()

def guess_order(d):
    if any(a > 31 for a, b, c in d): return 'ymd'
    if any(a > 12 for a, b, c in d): return 'dmy'
    if any(b > 12 for a, b, c in d): return 'mdy'
    def jumps(o):
        k = [(c, b, a) if o == 'dmy' else (c, a, b) for a, b, c in d]
        return sum(y < x for x, y in zip(k, k[1:]))
    return min(('dmy', 'mdy'), key=jumps)

def load(path, names=None, order=None):
    raw = []
    for line in read_text(path).replace('\r\n', '\n').replace('\r', '\n').split('\n'):
        line = line.replace('\u202f', ' ').replace('\u00a0', ' ')
        m = IPHONE.match(line) or ANDROID.match(line)
        if m: raw.append([m.groups()[:7], m[8]])
        elif raw: raw[-1][1] += '\n' + line
    if not raw: sys.exit('No messages recognised. Check that this is a WhatsApp chat export.')
    order = order or guess_order([tuple(map(int, g[:3])) for g, _ in raw])
    msgs, notices = [], []
    for g, rest in raw:
        a, b, c = map(int, g[:3])
        y, mo, d = {'dmy': (c, b, a), 'mdy': (c, a, b), 'ymd': (a, b, c)}[order]
        h = int(g[3])
        if g[6]: h = h % 12 + (12 if g[6][0] in 'pP' else 0)
        t = dt.datetime(y + 2000 if y < 100 else y, mo, d, h, int(g[4]), int(g[5] or 0))
        m = re.match(r'^([^\n:]{1,80}):(?: |$|(?=\n))(.*)$', rest, re.S)
        if not m: notices.append((t, None, rest)); continue
        who, x = m[1].strip(MARKS + ' ~'), m[2]
        edited = bool(EDITED.search(x)); x = EDITED.sub('', x).strip(' \n')
        # blank bodies are album headers: the pictures follow as their own messages
        if not x.strip(MARKS + ' \n') or NOTICE.search(x.strip(MARKS)) or (x.startswith('\u200e') and not SENT.match(x)):
            notices.append((t, who, x)); continue
        msgs.append(dict(t=t, who=(names or {}).get(who, who), x=x, edited=edited))
    msgs.sort(key=lambda m: m['t'])          # stable: keeps the export's order within a second
    return msgs, notices, order

def kind(x):
    m = MEDIA.match(x)
    if m: return next((g for g in m.groups() if g), 'media').lower()
    return 'poll' if 'POLL' in x[:6] else 'location' if x.lstrip(MARKS).lower().startswith('location:') else None
def plain(x):
    x = URL.sub(' ', MENTION.sub(' ', x))
    return re.sub('[\u200b-\u200f\u2060-\u2069]', '', x) if x.isascii() else re.sub('[\u200e\u200f\u2066-\u2069]', '', x)
def words(x): return re.findall(r"[^\W\d_]+(?:['’][^\W\d_]+)?[\u0900-\u0dff]*", plain(x).lower())

def stats(M, year, last_day, extra):
    P = [p for p, _ in C(m['who'] for m in M).most_common()]
    texts = [m for m in M if not kind(m['x'])]
    days = C(m['t'].date() for m in M)
    first = dt.date(year, 1, 1) if not extra['starts_late'] else M[0]['t'].date()
    span = (last_day - first).days + 1
    run = half = 0
    for half, (_, n) in enumerate(days.most_common(), 1):
        run += n
        if run >= len(M) / 2: break
    pairs, reply, broken, laughs = C(), collections.defaultdict(list), C(), C()
    for a, b in zip(M, M[1:]):
        gap = (b['t'] - a['t']).total_seconds()
        if gap >= 3 * 3600: broken[b['who']] += 1
        if a['who'] == b['who']: continue
        if gap <= 3600: pairs[tuple(sorted((a['who'], b['who'])))] += 1; reply[b['who']].append(gap)
        if gap <= 300 and any(c in b['x'] for c in LAUGH): laughs[a['who']] += 1
    tagged, answered, sent_tags, all_tags = C(), C(), C(), C()
    for i, m in enumerate(M):
        for n in {extra['names'].get(q.strip(MARKS), q.strip(MARKS)) for q in MENTION.findall(m['x'])}:
            if n in ('all', 'everyone'): all_tags[m['who']] += 1
            if n not in P or n == m['who']: continue
            sent_tags[m['who']] += 1; tagged[n] += 1
            for k in M[i + 1:]:
                if (k['t'] - m['t']).total_seconds() > 3600: break
                if k['who'] == n: answered[n] += 1; break
    used = {p: C() for p in P}
    for m in texts: used[m['who']].update(set(words(m['x'])))
    total = sum(used.values(), C()); size = {p: sum(used[p].values()) or 1 for p in P}; allw = sum(size.values())
    def giveaways(p):
        need = max(4, round(len([m for m in texts if m['who'] == p]) * .008)); out = []
        for w, c in used[p].items():
            if c < need: continue
            o = total[w] - c
            z = (math.log((c + .5) / (size[p] - c + .5)) - math.log((o + .5) / (allw - size[p] - o + .5))) / math.sqrt(1 / (c + .5) + 1 / (o + .5))
            out.append((z, w, c, total[w]))
        return [dict(word=w, messages=c, group_messages=t) for z, w, c, t in sorted(out, reverse=True)[:30]]
    rx = {'plan': r'\bplan(?:s|ning)?\b', 'cancel': r'\bcancel\w*', 'party': r'\bpart(?:y|ies)\b', 'sorry': r'\bsorry\b',
          'money': r'\b(?:money|paise|paisa|rupees?|dollars?|bucks|cash|budget)\b', 'food': r'\b(?:food|khana|lunch|dinner|breakfast|pizza|biryani|burger|chicken)\b'}
    rx.update(extra['words'])
    gaps = sorted(((b['t'] - a['t'], a['t'], b['t'], b['who']) for a, b in zip(M, M[1:])), key=lambda g: g[0], reverse=True)[:5]
    who = {}
    for p in P:
        mine = [m for m in M if m['who'] == p]; tx = [m for m in mine if not kind(m['x'])]; n = len(mine)
        short = C(plain(m['x']).strip().lower().rstrip('.! ') for m in tx if len(plain(m['x']).split()) == 1 and len(words(m['x'])) == 1)
        long = max(tx, key=lambda m: len(plain(m['x'])), default=None); busy = C(m['t'].date() for m in mine).most_common(1)[0]
        who[p] = dict(messages=n, share_pct=round(100 * n / len(M), 1), busiest_day=[str(busy[0]), busy[1]],
            late_night_pct=round(100 * sum(m['t'].hour < 5 for m in mine) / n, 1), silences_broken=broken[p],
            median_reply_seconds=statistics.median(reply[p]) if reply[p] else None,
            tags_sent=sent_tags[p], group_tags_sent=all_tags[p], tags_received=tagged[p],
            tags_answered_within_hour_pct=round(100 * answered[p] / tagged[p]) if tagged[p] else None,
            laughing_emojis_sent=sum(m['x'].count(c) for m in mine for c in LAUGH), laughs_earned=laughs[p],
            laughs_per_100=round(100 * laughs[p] / n, 1), messages_with_question=sum('?' in plain(m['x']) for m in tx),
            one_word_replies=sum(short.values()), common_one_word=short.most_common(12), edits=sum(m['edited'] for m in mine),
            media=dict(C(kind(m['x']) for m in mine if kind(m['x']))), links=sum(bool(URL.search(m['x'])) for m in mine),
            longest_message=dict(date=str(long['t']), words=len(long['x'].split()), start=long['x'][:120]) if long else None, giveaway_words=giveaways(p))
    replies = sum(pairs.values())
    involve = {p: round(100 * sum(v for k, v in pairs.items() if p in k) / replies, 1) if replies else 0 for p in P}
    return dict(year=year, first=str(M[0]['t']), last=str(M[-1]['t']), total=len(M), members=P,
        by_month=[sum(m['t'].month == i for m in M) for i in range(1, 13)], busiest_days=[[str(d), n] for d, n in days.most_common(10)],
        by_hour=[sum(m['t'].hour == h for m in M) for h in range(24)], by_weekday=C(m['t'].strftime('%A') for m in M).most_common(),
        days_covered=span, days_with_no_messages=span - len(days), days_holding_half=half,
        longest_silences=[dict(length=str(g[0]), start=str(g[1]), end=str(g[2]), broken_by=g[3]) for g in gaps],
        median_reply_seconds=statistics.median([g for v in reply.values() for g in v]) if replies else None,
        replies_between=[[a, b, n] for (a, b), n in pairs.most_common()], pct_of_replies_involving=involve,
        words={k: sum(len(re.findall(v, plain(m['x']), re.I)) for m in texts) for k, v in rx.items()},
        top_words=C(w for m in texts for w in words(m['x']) if len(w) > 2).most_common(60), people=who,
        definitions='reply: next person to write within 60 min. silence: 3+ hours. late night: 00:00-04:59. laugh earned: laughing emoji within 5 min, credited to the previous speaker.')

def dump(M, out):
    day = last = None; lines = []; who = None
    for m in M:
        if m['t'].date() != day: day = m['t'].date(); lines.append(f"\n## {day:%a %d %b}"); last = who = None
        k = kind(m['x']); x = f'<{k}>' if k and k not in ('poll', 'location') else URL.sub(lambda u: '<' + u[0][8:44] + '>', m['x'])
        x = re.sub('[\u200e\u2068\u2069]', '', x).replace('\n', ' / ')
        if last is None or (m['t'] - last).total_seconds() > 300: lines.append(f"[{m['t']:%H:%M}] {m['who']}: {x}")
        elif who == m['who']: lines[-1] += ' | ' + x
        else: lines.append(f"{m['who']}: {x}")
        last, who = m['t'], m['who']
    open(out, 'w', encoding='utf-8').write('\n'.join(lines)); print(f'{len(M)} messages written to {out}')

def check(M, page):
    s = open(page, encoding='utf-8').read(); s = re.sub(r'<style.*?</style>|<svg.*?</svg>', '', s, flags=re.S)
    s = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))); bad = 0; q = re.findall('“([^”]+)”', s)
    for t in q:
        t = t.strip(); hit = [m for m in M if t in re.sub(r'\s+', ' ', m['x'])]
        bad += not hit; print('ok     ' if hit else 'MISSING', repr(t), [(m['who'], f"{m['t']:%d %b %H:%M}") for m in hit[:2]])
    print(f'{len(q)} quotes, {bad} not found word for word'); print('used twice:', [t for t, n in C(q).items() if n > 1 and len(t.split()) > 1] or 'none')
    print('long digit runs (phone numbers, codes?):', re.findall(r'\d[\d ]{7,}\d', s) or 'none'); return bad

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('--names'); a.add_argument('--date-order', choices=['dmy', 'mdy', 'ymd']); a.add_argument('chat')
    s = a.add_subparsers(dest='cmd', required=True); s.add_parser('years'); s.add_parser('odd')
    for c, extra in (('dump', ['out']), ('find', ['regex']), ('stats', ['out']), ('check', ['page'])):
        p = s.add_parser(c); p.add_argument('year', type=int); [p.add_argument(e) for e in extra]
        if c == 'find': p.add_argument('--who')
        if c == 'stats': p.add_argument('--word', action='append', default=[])
    o = a.parse_args(); names = json.load(open(o.names, encoding='utf-8')) if o.names else {}
    A, notices, order = load(o.chat, names, o.date_order)
    if o.cmd == 'years':
        print(f'Date order read as {order}. {len(notices)} system notices left out.')
        for y, n in sorted(C(m['t'].year for m in A).items()):
            Y = [m for m in A if m['t'].year == y]
            print(f"{y}: {n:,} messages, {Y[0]['t']:%d %b %H:%M} to {Y[-1]['t']:%d %b %H:%M}", dict(C(m['who'] for m in Y).most_common()))
        return
    if o.cmd == 'odd':
        for k, n in C((w, re.sub(r'\d+', '#', x[:90])) for _, w, x in notices).most_common(60): print(n, k)
        return
    M = [m for m in A if m['t'].year == o.year]
    if not M: sys.exit(f'No messages in {o.year}. Years in this chat: {sorted({m["t"].year for m in A})}')
    if o.cmd == 'dump': dump(M, o.out)
    if o.cmd == 'find':
        for m in M:
            if re.search(o.regex, m['x'], re.I) and (not o.who or m['who'] == o.who): print(f"{m['t']:%d %b %H:%M:%S}", m['who'], repr(m['x'][:300]))
    if o.cmd == 'stats':
        end = A[-1]['t'].date() if A[-1]['t'].year == o.year else dt.date(o.year, 12, 31)
        S = stats(M, o.year, end, dict(names=names, words=dict(w.split('=', 1) for w in o.word), starts_late=A[0]['t'].year == o.year))
        json.dump(S, open(o.out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(json.dumps({k: v for k, v in S.items() if k not in ('people', 'top_words')}, ensure_ascii=False, indent=1)); print('Full results in', o.out)
    if o.cmd == 'check': sys.exit(1 if check(M, o.page) else 0)
if __name__ == '__main__': main()
