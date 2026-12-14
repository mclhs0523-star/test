// Writes subs.ass (lyrics + title cards) for burning into the video with ffmpeg.
import fs from 'node:fs';
import { LYRICS } from './src/lyrics.js';
const ts = (s) => { const h = Math.floor(s / 3600), m = Math.floor(s / 60) % 60, x = (s % 60).toFixed(2).padStart(5, '0'); return `${h}:${String(m).padStart(2, '0')}:${x}`; };
let ass = `[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Lyric,Noto Sans CJK KR,40,&H00FFFFFF,&H00FFFFFF,&H00602010,&H80000000,-1,0,0,0,100,100,1,0,1,3.2,1.5,2,60,60,44,1
Style: Title,Noto Serif CJK KR,84,&H00FFFFFF,&H00FFFFFF,&H00801A10,&H80000000,-1,0,0,0,100,100,2,0,1,4,2,5,40,40,40,1
Style: Sub,Noto Sans CJK KR,34,&H00E8F0FF,&H00FFFFFF,&H00602010,&H80000000,0,0,0,0,100,100,6,0,1,2.5,1,5,40,40,40,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
`;
const ev = (st, a, b, txt) => { ass += `Dialogue: 0,${ts(a)},${ts(b)},${st},,0,0,0,,${txt}\n`; };
ev('Title', 0.9, 5.6, '{\\fad(500,400)\\pos(640,330)}360번의 절규');
ev('Sub', 1.4, 5.6, '{\\fad(500,400)\\pos(640,420)}본창섭');
ev('Title', 98.9, 101.0, '{\\fad(200,400)\\pos(640,140)\\fs70}⚔ 최후의 결투 ⚔');
ev('Sub', 99.2, 101.0, '{\\fad(200,400)\\pos(640,215)}주인공  VS  교수');
for (const l of LYRICS) ev('Lyric', l.start, l.end, `{\\fad(150,150)}${l.text}`);
ev('Title', 126.6, 129.6, '{\\fad(600,500)\\pos(640,300)}360번의 절규');
ev('Sub', 127.2, 129.6, '{\\fad(600,500)\\pos(640,390)}다시 일어설 모든 수험생에게');
fs.writeFileSync(new URL('./subs.ass', import.meta.url), ass);
console.log('subs.ass written,', LYRICS.length, 'lines');
