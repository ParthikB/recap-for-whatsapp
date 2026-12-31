#!/usr/bin/env python3
"""Complete recap for an INVENTED group, to show how the pieces fit together.
Copy the structure, not the content. In a real build, take every number from stats.json (S below).
Run:  python3 example_build.py OUTPUT_FOLDER"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))   # use the skill's own path in a copy
from recap_kit import *

# S = json.load(open('stats.json'))  -- invented numbers here
MONTHS = [310, 205, 98, 240, 260, 412, 388, 190, 215, 230, 340, 505]
PAIRS = [['Tara', 'Omar', 310], ['Tara', 'Lin', 254], ['Tara', 'Beto', 230], ['Omar', 'Lin', 120], ['Omar', 'Beto', 96], ['Lin', 'Beto', 71]]
total = sum(MONTHS)

KETTLE = '''<path d="M60 40 Q100 -6 146 40" fill="none"/><path d="M166 84 Q182 78 184 58" fill="none" stroke-width="15"/>
<path d="M102 40 C158 40 182 76 182 114 C182 160 152 184 102 184 C52 184 22 160 22 114 C22 76 46 40 102 40Z" fill="{fill}"/><circle cx="102" cy="34" r="9" fill="#fff"/>'''
cast = Cast({'Tara': dict(face='focused', prop='clipboard'), 'Omar': dict(face='laughing', prop='ball'),
             'Lin': dict(face='surprised', prop='camera'), 'Beto': dict(face='sleepy', prop='mug')}, KETTLE)
SNAIL = '''<g transform="translate(-6 0) scale(.95)"><path d="M20 186 H176 Q200 186 200 150 V120" fill="none" stroke-width="30"/><path d="M20 186 H176 Q200 186 200 150 V120" fill="none" stroke="#F6D27A" stroke-width="16"/>
<circle cx="98" cy="118" r="62" fill="#FF9F45"/><path d="M98 118 q0 -18 18 -14 q22 8 12 34 q-16 26 -46 14 q-30 -18 -18 -54 q20 -34 58 -24" fill="none"/><path d="M192 112 L184 82 M208 112 L214 82" fill="none"/><circle cx="184" cy="78" r="6" fill="{D}"/><circle cx="214" cy="78" r="6" fill="{D}"/></g>'''
R = Recap('Kettle Club 2025')

place = lambda n, x, y, h=170: f'<div class="abs" style="left:{x}px;top:{y}px">{cast.full(n, h)}</div>'
R.page(PINK, f'''<div class="abs" style="left:28px;top:28px;right:28px"><div class="sk" style="font-size:66px;line-height:.98">Kettle Club</div><div class="sk" style="font-size:42px;color:{YELLOW}">2025</div>
<p style="font-size:20px;font-weight:600">{len(cast.m)} members and {total:,} messages.</p></div>
<div class="abs" style="left:0;right:0;top:570px;height:330px;background:{YELLOW};border-top:5px solid {DARK}"></div>
{place('Tara', 60, 222)}{place('Omar', 280, 222)}{place('Lin', 60, 413)}{place('Beto', 280, 413)}
<div class="abs" style="left:28px;right:28px;top:650px;color:{DARK}"><div class="sk" style="font-size:58px;line-height:1">The tent is still in the car</div><p style="font-size:20px;font-weight:600;margin-top:14px">Inside: one camping trip, nine weekends, no camping.</p></div>''')

R.page(YELLOW, f'''<h1>How the year sounded</h1><div><b class="lb">Messages per month</b>{month_chart(MONTHS, (1, 3, 6, 12))}</div>
<ul class="mon"><li><b>January</b><span>Nine days of deciding who owns the big pan.</span></li><li><b>March</b><span>The quietest month. Lin was in exams.</span></li><li><b>June</b><span>The tent arrived, and so did 40 photos of it.</span></li><li><b>December</b><span>The loudest month, thanks to one burnt cake.</span></li></ul>
<div class="box ink"><span class="sk" style="font-size:54px;color:{YELLOW};line-height:1">41 days</span><p>hold half of all your messages. On 88 other days, nobody typed anything at all.</p></div>''')

story = [('2 Jun', 'Tara buys a tent for four. Everyone promises to use it before the month ends.'), ('14 Jun', 'First weekend picked. It rains from Friday to Monday.'), ('5 Jul', 'Second weekend. Beto oversleeps and wakes up at 2 pm.'), ('19 Jul', 'Omar asks who has the tent. It is in his car.'), ('30 Aug', 'The fifth date is announced. Nobody replies for two days.'), ('12 Oct', 'Lin suggests camping in the living room. Beto says that is still too far.'), ('28 Dec', 'Tara asks for the tent back. It is still in the car, under a second tent.')]
R.page(PALE, f'''<h1>The trip that stayed in the car</h1><div class="tl">{''.join(f'<div class="ti"><b>{d}</b><i></i><p>{t}</p></div>' for d, t in story)}</div>
<div class="box row" style="background:{PINK};color:{WHITE}">{cast.head('Omar', 104)}<div><b class="lb" style="color:{YELLOW}">Quote of the year</b><div class="qt" style="font-size:27px">“technically the tent has travelled a lot”</div><p>Omar, 28 December</p></div></div>''')

plans = [('Camping, June to December', 'Nine weekends were offered. The tent went to all of them.', 'Did not survive', PINK, WHITE), ('Running club, 3 January', 'Founded at 9:10 pm. Ended when Beto saw the start time.', 'Lasted 11 minutes', YELLOW, DARK), ('Dumpling night, 8 February', 'Lin taught everyone to fold. She posted 23 photos.', 'Survived', WHITE, GREEN), ('Quiet week, March', 'No messages until someone found a cat.', 'Lasted four days', SKY, DARK), ('New year at Tara’s', 'Planned in one evening, with a list.', 'Survived', WHITE, GREEN)]
R.page(GREEN, f'''<h1>Plans, a survival report</h1><div class="pls">{''.join(f'<div class="pln"><div><b>{a}</b><p>{b}</p></div><span class="stamp" style="background:{c};color:{f}">{v}</span></div>' for a, b, v, c, f in plans)}</div>
<div class="box two" style="background:{YELLOW};color:{DARK}"><div><span class="sk big">64</span><b>times you said “plan”</b></div><div><span class="sk big">21</span><b>times you said “cancel”</b></div></div>''')

R.page(SKY, f'''<h1>Most replies go through Tara</h1>{reply_map(cast, PAIRS, star='Tara')}<p>Thicker line, more replies within an hour. Tara and Omar lead with 310. Lin and Beto are the quietest pair, with 71.</p>
<div class="box" style="background:{WHITE}"><b class="lb">When you are most alive</b><p>Sundays, and the hour after 9 pm. Mid-chat, the usual reply takes 54 seconds.</p></div>''')

big = [('okay', 402, 100, PINK), ('tea', 188, 72, YELLOW), ('plan', 64, 54, SKY), ('cake', 31, 40, PALE), ('sorry', 9, 25, WHITE)]
give = [('Tara', 'listen', 'Starts 52 of her messages'), ('Omar', 'tbh', 'In 77 messages, and in nobody else’s'), ('Lin', 'waittt', 'Always with three Ts, 29 times'), ('Beto', 'later', '41 of the group’s 50 are his')]
R.page(DARK, f'''<h1 style="color:{YELLOW}">The group in words</h1><div class="ws">{''.join(f'<div><span class="sk" style="font-size:{z}px;color:{c}">{w}</span><b style="font-size:{max(20, z * .36):.0f}px">{n}</b></div>' for w, n, z, c in big)}</div>
<div><h2 style="color:{YELLOW};margin-bottom:8px">Words that give you away</h2><div class="gv">{''.join(f'<div>{cast.head(p, 58)}<span class="sk" style="color:{cast.colour(p)}">{w}</span><p><b>{p}.</b> {t}</p></div>' for p, w, t in give)}</div></div>''')

R.member_page(cast, 'Tara', 'The organiser', 'owl', 'owl', 'Sees everything, remembers every date, and is awake when you are not.', [('1,120', 'messages, the most'), ('14', 'lists posted'), ('96%', 'of her tags answered')], 'Her shortest message of the year was “no.” It ended a 40-minute debate about paper plates.', 'I made a list of the lists', '4 May, with a list', YELLOW)
R.member_page(cast, 'Omar', 'The tent keeper', 'homing pigeon', 'homing_pigeon', 'Always carrying something that belongs to somebody else.', [('210', 'laughing emojis sent, the most'), ('9', 'weekends with a tent in the car'), ('38s', 'usual reply time, the fastest')], 'He asked who had the tent on 19 July. It took him six minutes to check his own car.', 'found it. it was me', '19 July, 6:21 pm', SKY)
R.member_page(cast, 'Lin', 'The archivist', 'meerkat', 'meerkat', 'Pops up, takes a photo of everything, and disappears.', [('143', 'photos posted, the most'), ('5.1', 'laughs per 100 messages, the most'), ('29', 'times she typed “waittt”')], 'She broke the longest silence of the year, after six days, with a photo of a cat.', 'nobody move I need the good angle', '8 February, dumpling night', GREEN)
R.member_page(cast, 'Beto', 'The late arrival', 'snail', SNAIL, 'Never in a hurry, and somehow still there at the end.', [('41', 'uses of “later”'), ('19%', 'of messages after midnight, the most'), ('6', 'alarms mentioned')], 'He was on time once, on 31 December. Three people took a photo.', 'my alarm and I are not speaking', '5 July, 2:04 pm', PALE)

flags = [('Tara', 'Group accountant', 'Sent a spreadsheet about soup.', 'Remembered every birthday, and brought the candles.'), ('Omar', 'Never gives up', 'Suggested the same campsite nine times.', 'Drove everyone home after dumpling night.'), ('Lin', 'Most dramatic', 'Typed “waittt” and then left for an hour.', 'Printed the group photo for all four of you.'), ('Beto', 'Driest replies', 'Answered a 12-line plan with “k”.', 'Stayed behind to wash every dish on 8 February.')]
R.page(WHITE, f'''<h1>Red flag, green flag</h1><div class="fl">{''.join(f'<div class="fr">{cast.head(n, 92)}<div><h3>{n}: {t}</h3><p>{flag(PINK)}{r}</p><p>{flag(GREEN)}{g}</p></div></div>' for n, t, r, g in flags)}</div>''')

moments = [('8 Feb', 'Dumpling night', 'Lin taught the fold. Beto invented a new one that held no filling.'), ('21 Mar', 'The cat', 'Six silent days ended with one photo of a cat on a scooter.'), ('4 May', 'List of lists', 'Tara made one. It had a second page.'), ('19 Jul', 'The missing tent', 'Omar searched for six minutes and found it behind his own seat.'), ('12 Oct', 'Indoor camping', 'Lin pitched the idea. Nobody pitched the tent.'), ('24 Dec', 'The cake', 'It was meant to be brown. It was not meant to be black.')]
R.page(YELLOW, f'''<h1>Moments we should frame</h1><div class="mo">{''.join(f'<div><b class="dt">{d}</b><h3>{t}</h3><p>{x}</p></div>' for d, t, x in moments)}</div>
<div class="box gn" style="background:{GREEN};color:{WHITE}"><h2 style="color:{YELLOW}">Good news desk</h2><p><b>Exams:</b> Lin passed all of them.</p><p><b>Jobs:</b> Omar started a new one in May.</p><p><b>Trips:</b> Beto saw the sea, and was on time for it.</p><p><b>Birthdays:</b> Tara 9 Jan, Lin 2 Apr, Beto 17 Aug, Omar 30 Nov.</p></div>''', 'tight')

quiz = ['who put soup in the group album', 'I can be there in 5 or 50', 'this is not on the list', 'the pan has feelings', 'define early']
R.page(SKY, f'''<h1>Who said it?</h1><ol class="qz">{''.join(f'<li>“{q}”</li>' for q in quiz)}</ol><div class="ans">1 Lin &nbsp; 2 Omar &nbsp; 3 Tara &nbsp; 4 Omar &nbsp; 5 Beto</div>
<div class="box" style="background:{WHITE}"><h2>Cases still open</h2><ul><li>Who really owns the big pan?</li><li>Whose cat was it?</li><li>What was in the 23 unlabelled jars?</li></ul></div>
<div><h2>Fill in 2026</h2><div class="pd"><p>The tent will first be opened on <u></u></p><p>Tara’s next list will be about <u></u></p><p>Beto will be on time <u></u> times</p><p>Lin will type “waittt” because of <u></u></p><p>Omar will find <u></u> in his car</p></div></div>
<div class="box" style="background:{PINK};color:{WHITE}"><b style="font-size:20px">Next up: breakfast at Tara’s, 1 January 2026.</b></div>''', 'tight')

lines = [('Tara', 'without you, I’d have no plans and far too many paper plates.'), ('Omar', 'without you, nothing lost would ever be found.'), ('Lin', 'without you, I’d have no proof that any of this happened.'), ('Beto', 'without you, nobody would be here at the end of the night.')]
R.page(DARK, f'''<h1 style="color:{YELLOW}">A letter from your group chat</h1><p>Dear four,</p><p>You sent me {total:,} messages this year. I kept every one.</p>
<div class="le">{''.join(f'<div>{cast.head(n, 54)}<p><b style="color:{cast.colour(n)}">{n}</b>, {t}</p></div>' for n, t in lines)}</div>
<p>Next year there will be a new job, a new city and fewer free Sundays. Some weeks I may go quiet. That’s okay. I was silent for 88 days this year, and every time, one of you came back.</p>
<div><p>I’ll be here.</p><div class="sk" style="font-size:46px;color:{PALE};line-height:1.15">Kettle Club</div></div><div class="box" style="background:{YELLOW};color:{DARK}"><p><b>P.S.</b> The tent says hello. It would like to go outside.</p></div>''', 'let')
R.save(sys.argv[1] if len(sys.argv) > 1 else 'out', 'Kettle Club 2025')
