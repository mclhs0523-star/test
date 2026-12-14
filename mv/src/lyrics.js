// Lyric lines with display times (seconds). Shared by the page (lip sync) and the subtitle generator.
const V1 = ['수만 명의 고삼들, 같은 꿈을 꾸며 달려왔지', '수능 날, 그 떨림, 아직도 잊을 수가 없어', '최선을 다했기에 후회는 없다 생각했는데', '합격자 발표날, 화면 속 숫자에 무너져 내렸어'];
const CH = ['360, 360, 차라리 0을 주지', '교수 이 쓰벌아 어떻게 나한테 예비 360을 줄 수가…', '내 노력, 내 열정, 다 무시하는 거야 뭐야', '희망 고문 그만하고 제발 현실을 직시하라고'];
const V2 = ['추가 합격 기다림, 매일 밤 전화만 붙잡고', '새로 고침 버튼, 닳도록 누르고 또 눌러봐도', '내 자린 없는 것 같아, 현실이 서서히 다가와', '재수라는 막막함, 두려움에 자꾸만 눈물이 나'];
const BR = ['하지만 포기하지 않아, 다시 한번 일어설 거야', '넘어져도 괜찮아, 아직 젊고 기회는 많으니까', '내년엔 당당하게, 합격증 거머쥐고 말 거야', '360이라는 숫자, 오히려 독이 되어 날 더 강하게…'];
const block = (lines, t0, end, step = 3.16) => lines.map((text, i) => ({ text, start: t0 + i * step, end: i === lines.length - 1 ? end : t0 + (i + 1) * step - 0.1 }));
export const LYRICS = [
  ...block(V1, 6.2, 19.0), ...block(CH, 19.3, 31.8), ...block(V2, 44.8, 57.8), ...block(CH, 58.1, 70.0),
  ...block(BR, 76.5, 88.8), ...block(CH, 95.6, 108.8),
];
export const singingAt = (t) => LYRICS.some(l => t >= l.start + 0.1 && t <= l.end - 0.2);
