window.ENG_DATA = (window.ENG_DATA || []).concat([
  {
    id: 'e01',
    no: 1,
    type: '목적',
    typeName: '글의 목적',
    topic: '청소년 독서 동아리의 책 기부 요청',
    difficulty: '기본',
    timeSec: 60,
    direction: '다음 글의 목적을 고르시오.',
    passage: [
      [
        `Hi Ms. Park,`,
        `I'm writing on behalf of the Hanul Youth Reading Club, a group of twenty middle school students who meet every Saturday at the community center.`,
        `On December 27, we are planning a small "Winter Book Fair" where younger children can pick out books to take home for free.`,
        `We have already collected about 150 books, but we are still short of picture books for ages five to eight.`,
        `We heard that your bookstore recently replaced its children's display and may have gently used copies it no longer needs.`,
        `Could you possibly donate any of them to our fair?`,
        `We would be happy to pick them up at a time that suits you, and we will gladly put your store's name on our thank-you poster.`,
        `Please let us know by December 20 if this is possible.`,
        `Thank you for reading.`,
        `Sincerely, Minjun Lee / Hanul Youth Reading Club`
      ]
    ],
    options: [
      `동아리 회원을 새로 모집하려고`,
      `책 나눔 행사에 쓸 책을 지원받으려고`,
      `서점의 아르바이트생을 구하려고`,
      `지역 도서관의 이용 시간을 안내하려고`,
      `겨울 방학 독서 캠프 참가를 신청하려고`
    ],
    answer: 1,
    evidence: `"we are still short of picture books ... Could you possibly donate any of them to our fair?"에서 서점 주인에게 책 나눔 행사(겨울 책 잔치)에 쓸 그림책을 기부해 달라고 요청하고 있습니다.`,
    explain: [
      { en: `I'm writing on behalf of the Hanul Youth Reading Club, a group of twenty middle school students who meet every Saturday at the community center.`, ko: `저는 매주 토요일 주민센터에서 모이는 중학교 학생 20명의 모임인 한울 청소년 독서 동아리를 대표해 글을 씁니다.`, note: `on behalf of ~ : ~을 대표하여 / a group of ... who ... : 동격 관계사` },
      { en: `On December 27, we are planning a small "Winter Book Fair" where younger children can pick out books to take home for free.`, ko: `12월 27일에 어린 동생들이 책을 골라 무료로 가져갈 수 있는 작은 '겨울 책 잔치'를 열 계획입니다.`, note: `where : 장소 명사(a fair)를 받는 관계부사 / pick out : 골라내다` },
      { en: `We have already collected about 150 books, but we are still short of picture books for ages five to eight.`, ko: `우리는 이미 약 150권을 모았지만, 5~8세용 그림책은 아직 부족합니다.`, note: `have collected : 현재완료(완료) / be short of : ~이 부족하다` },
      { en: `We heard that your bookstore recently replaced its children's display and may have gently used copies it no longer needs.`, ko: `서점에서 최근 아동 도서 진열대를 바꾸면서 더 이상 필요 없는 상태가 괜찮은 중고 도서가 있으실 수 있다고 들었습니다.`, note: `may have p.p. : ~했을지도 모른다(과거 추측) / it no longer needs : 목적격 관계대명사 생략` },
      { en: `Could you possibly donate any of them to our fair?`, ko: `그런 책 중 일부를 저희 행사에 기부해 주실 수 있을까요?`, note: `Could you possibly ~? : 정중한 부탁 / donate A to B : A를 B에 기부하다` },
      { en: `We would be happy to pick them up at a time that suits you, and we will gladly put your store's name on our thank-you poster.`, ko: `편하신 시간에 저희가 직접 찾아가겠고, 감사 포스터에 서점 이름을 정성껏 올리겠습니다.`, note: `at a time that suits you : 시간 명사 뒤 주격 관계대명사 that / put A on B` },
      { en: `Please let us know by December 20 if this is possible.`, ko: `가능하시다면 12월 20일까지 알려 주세요.`, note: `if : 명사절 접속사(~인지) / by : ~까지(기한)` }
    ],
    why: [
      `동아리 회원은 이미 20명이 모여 있다고 소개했을 뿐, 새 회원 모집의 목적은 없습니다.`,
      `정답 — 'still short of picture books', 'Could you possibly donate any of them to our fair?'에서 책 기부를 요청하는 것이 글의 목적임을 알 수 있습니다.`,
      `아르바이트생을 구한다는 내용은 글 어디에도 없습니다.`,
      `도서관 이용 시간 안내는 전혀 다루지 않고 있습니다.`,
      `캠프 참가 신청이 아니라 '겨울 책 잔치'에 쓸 책을 부탁하는 글입니다.`
    ],
    strategy: `목적 문제는 'Could you ~?', 'Please ~' 같은 요청 문장을 먼저 찾으세요. 첫 문장이 아니라 요청이 나오는 대목에 정답이 숨어 있습니다. '무엇을 왜 부탁하는지'를 한 문장으로 바꿔 말할 수 있으면 끝!`
  },
  {
    id: 'e02',
    no: 2,
    type: '심경',
    typeName: '심경·분위기',
    topic: '무대에 오르기 직전에서 연주를 마친 뒤까지',
    difficulty: '기본',
    timeSec: 60,
    direction: '다음 글에 드러난 필자의 심경으로 가장 적절한 것은?',
    passage: [
      [
        `We stood backstage in the dark, my hands cold around the paper cup of water.`,
        `Through the heavy curtain I could hear the audience filling row after row.`,
        `For three months I had practiced my violin solo every night, yet now the first note seemed to have disappeared from my memory.`,
        `Then the director tapped my shoulder and whispered, "Just play the way you did this morning."`,
        `I stepped into the light, raised the bow, and the sound that came out was simple and steady.`,
        `When the last note faded, the clapping rolled over me like warm water.`,
        `I realized, with a long breath, that I had not forgotten anything.`
      ]
    ],
    options: [
      `두려움 → 기대`,
      `불안 → 안도`,
      `분노 → 후회`,
      `지루함 → 설렘`,
      `허탈감 → 슬픔`
    ],
    answer: 1,
    evidence: `"my hands cold", "the first note seemed to have disappeared"에서는 긴장과 불안이, "with a long breath, that I had not forgotten anything"에서는 긴장이 풀리며 안도하는 마음이 드러납니다.`,
    explain: [
      { en: `We stood backstage in the dark, my hands cold around the paper cup of water.`, ko: `우리는 어두운 무대 뒤에 서 있었고, 물컵을 쥔 내 손은 차가웠습니다.`, note: `backstage : 무대 뒤 / with my hands cold : 부대상황을 나타내는 구` },
      { en: `Through the heavy curtain I could hear the audience filling row after row.`, ko: `무거운 막 너머로 객석이 한 줄 한 줄 차 가는 소리가 들렸습니다.`, note: `heavy curtain : 두꺼운 막 / row after row : 줄줄이, 차례로` },
      { en: `For three months I had practiced my violin solo every night, yet now the first note seemed to have disappeared from my memory.`, ko: `석 달 동안 매일 밤 바이올린 독주를 연습했는데, 이제 첫 음 하나가 기억에서 사라진 것만 같았습니다.`, note: `had practiced : 과거완료(대과거) / seem to have p.p. : ~했던 것 같다` },
      { en: `Then the director tapped my shoulder and whispered, "Just play the way you did this morning."`, ko: `그때 감독이 내 어깨를 가볍게 두드리며 속삭였습니다. "오늘 아침에 연주하던 그대로만 해."`, note: `tap : 가볍게 두드리다 / the way : ~하던 방식대로` },
      { en: `I stepped into the light, raised the bow, and the sound that came out was simple and steady.`, ko: `빛 속으로 한 걸음 나가 활을 올렸고, 흘러나온 소리는 소박하고 흔들림이 없었습니다.`, note: `steady : 흔들리지 않는, 안정된` },
      { en: `When the last note faded, the clapping rolled over me like warm water.`, ko: `마지막 음이 잦아들자, 박수 소리가 따뜻한 물결처럼 내게 밀려왔습니다.`, note: `fade : 잦아들다 / roll over : 밀려오다` },
      { en: `I realized, with a long breath, that I had not forgotten anything.`, ko: `길게 숨을 내쉬며, 나는 아무것도 잊지 않았다는 것을 깨달았습니다.`, note: `with a long breath : 길게 숨을 들이쉬며 / had not forgotten : 과거완료` }
    ],
    why: [
      `연주를 시작하기 전에는 기대가 아니라 긴장과 불안이 두드러집니다.`,
      `정답 — 손이 차가울 정도의 긴장(불안)이 마지막 문장의 긴 숨과 '아무것도 잊지 않았다'는 깨달음(안도)으로 이어집니다.`,
      `분노나 후회를 드러내는 표현이 없습니다.`,
      `지루함과는 거리가 멀고, 마지막 심경도 설렘이 아니라 안도입니다.`,
      `허탈감이나 슬픔이 아니라 긴장이 풀리는 안도감이 느껴집니다.`
    ],
    strategy: `심경 문제는 '신체 반응(손이 차다) → 생각의 흐름(첫 음이 사라졌다?) → 결과(긴 숨, 잊지 않았다)'를 따라가면 풀려요. 마지막 문장의 '긴 숨' 같은 표현이 심경의 방향을 결정합니다.`
  },
  {
    id: 'e03',
    no: 3,
    type: '주장·요지·주제·제목',
    typeName: '주장·요지·주제·제목',
    topic: '공공도서관은 주민 모두의 공간이어야 한다는 주장',
    difficulty: '표준',
    timeSec: 70,
    direction: '다음 글에서 필자가 주장하는 바로 가장 적절한 것은?',
    passage: [
      [
        `Many cities still judge their libraries by the number of books on the shelves and the books lent each year.`,
        `Such figures are easy to report, but they miss the point.`,
        `People come to a library to meet neighbors, to study in a quiet corner, and to use a computer when their home has none.`,
        `If a library is valued only as a storage room for books, these everyday functions fade from the budget and eventually from the building itself.`,
        `A modern library should therefore be planned as a shared room for the whole community, not simply as a warehouse of volumes.`,
        `Books remain at its heart, but they are the reason people gather, not the only service the building provides.`
      ]
    ],
    options: [
      `도서관은 장서 수와 대출 실적을 기준으로 평가되어야 한다.`,
      `도서관은 책을 보관하는 일에만 집중할수록 가치가 높아진다.`,
      `공공도서관은 주민 모두가 함께 쓰는 공간으로 설계되고 운영되어야 한다.`,
      `지역 도서관의 운영 예산은 주민의 자발적인 기부로 충당되어야 한다.`,
      `전자 자료가 종이책을 대신하여 도서관의 중심이 되어야 한다.`
    ],
    answer: 2,
    evidence: `"A modern library should therefore be planned as a shared room for the whole community, not simply as a warehouse of volumes."라는 중심 문장에서 도서관을 주민 모두의 공유 공간으로 설계해야 한다고 주장합니다.`,
    explain: [
      { en: `Many cities still judge their libraries by the number of books on the shelves and the books lent each year.`, ko: `많은 도시가 여전히 서가에 꽂힌 책의 수와 해마다 대출된 책의 수로 도서관을 평가합니다.`, note: `judge A by B : B로 A를 판단하다` },
      { en: `Such figures are easy to report, but they miss the point.`, ko: `그런 수치는 보고하기는 쉽지만 핵심을 놓칩니다.`, note: `miss the point : 핵심을 놓치다` },
      { en: `People come to a library to meet neighbors, to study in a quiet corner, and to use a computer when their home has none.`, ko: `사람들은 이웃을 만나고, 조용한 구석에서 공부하고, 집에 컴퓨터가 없을 때 컴퓨터를 쓰려고 도서관에 옵니다.`, note: `to meet ... , to study ... , to use ... : 병렬 부정사 / none : 앞의 a computer 반복을 피한 대명사` },
      { en: `If a library is valued only as a storage room for books, these everyday functions fade from the budget and eventually from the building itself.`, ko: `도서관이 책을 보관하는 창고로만 평가된다면, 이런 일상적 기능은 예산에서 사라지고 결국 건물에서도 사라집니다.`, note: `be valued as : ~으로 평가되다 / fade from : ~에서 사라지다` },
      { en: `A modern library should therefore be planned as a shared room for the whole community, not simply as a warehouse of volumes.`, ko: `따라서 현대의 도서관은 단순히 책을 쌓아 두는 창고가 아니라, 온 지역 주민을 위한 공유 공간으로 계획되어야 합니다.`, note: `should be p.p. : ~되어야 한다 / as A, not simply as B : A로서, 단지 B가 아니라` },
      { en: `Books remain at its heart, but they are the reason people gather, not the only service the building provides.`, ko: `책은 여전히 도서관의 중심에 있지만, 책은 사람들이 모이는 이유일 뿐 그 건물이 제공하는 유일한 서비스는 아닙니다.`, note: `at its heart : 중심에 / the only service (that) the building provides : 목적격 관계대명사 생략` }
    ],
    why: [
      `장서와 대출 실적으로 평가하는 태도는 필자가 '핵심을 놓친다'고 비판한 내용입니다.`,
      `책 보관에만 집중하면 일상적 기능이 사라진다고 경고했으므로 정반대입니다.`,
      `정답 — 'should therefore be planned as a shared room for the whole community'가 필자의 주장입니다.`,
      `예산을 기부로 충당하자는 내용은 글에 전혀 없습니다.`,
      `전자 자료에 대한 언급은 없으며, 필자는 책의 가치도 인정하고 있습니다.`
    ],
    strategy: `주장 문제는 'therefore / should / must' 뒤에 붙는 문장을 먼저 찾으세요. 이 글은 "A modern library should therefore be planned as a shared room ~, not simply as a warehouse"가 중심 문장입니다. 필자가 비판한 내용(①·②)을 그대로 뒤집어 놓은 선택지가 단골 함정이에요.`
  },
  {
    id: 'e04',
    no: 4,
    type: '밑줄',
    typeName: '밑줄의 의미',
    topic: '계획에서 벗어난 수업이 더 깊은 이해를 만든다',
    difficulty: '표준',
    timeSec: 70,
    direction: '밑줄 친 부분이 의미하는 바로 가장 적절한 것은?',
    passage: [
      [
        `After my first year of teaching, I threw away my carefully planned lessons.`,
        `I had assumed that a good teacher moves through the material in a straight line, without a pause or a wrong turn.`,
        `My students taught me otherwise.`,
        `The classes they remembered most were the ones in which a question led us somewhere I had not intended to go, and where our mistakes became the starting point for the next lesson.`,
        `A map drawn in advance is useful, but it cannot show the streets people actually live on.`,
        `In the classroom, {{u|the detour was often the shortest road to understanding}}.`
      ]
    ],
    options: [
      `계획에서 벗어난 우회가 오히려 이해에 이르는 더 빠른 길이 된다.`,
      `교사는 수업 중에 실수를 하지 않도록 계획을 더 촘촘히 짜야 한다.`,
      `학생들은 정해진 순서대로 배울 때 가장 빨리 이해한다.`,
      `수업은 예정된 진도와 상관없이 늘 일정하게 진행되어야 한다.`,
      `지도 없이 떠나는 수업이 언제나 가장 좋은 결과를 낳는다.`
    ],
    answer: 0,
    evidence: `앞 문장에서 '예상하지 못한 질문과 실수(the detour)'가 다음 수업의 출발점이 되었다고 했고, 마지막 문장에서 그것이 '이해로 가는 가장 짧은 길'이었다고 정리합니다.`,
    explain: [
      { en: `After my first year of teaching, I threw away my carefully planned lessons.`, ko: `첫해 수업을 마친 뒤, 나는 정성껏 짜 둔 수업 계획안을 버렸습니다.`, note: `throw away : 버리다 / carefully planned : 과거분사구가 lesson 수식` },
      { en: `I had assumed that a good teacher moves through the material in a straight line, without a pause or a wrong turn.`, ko: `나는 좋은 교사는 멈춤도, 잘못 든 길도 없이 교재를 곧장 직선으로 나아간다고 생각했었습니다.`, note: `had assumed : 과거완료(대과거) / assume that ~ : ~라고 생각하다 / in a straight line : 직선으로` },
      { en: `My students taught me otherwise.`, ko: `학생들이 내게 다른 사실을 가르쳐 주었습니다.`, note: `otherwise : 그와 달리, 다르게` },
      { en: `The classes they remembered most were the ones in which a question led us somewhere I had not intended to go, and where our mistakes became the starting point for the next lesson.`, ko: `학생들이 가장 많이 기억하는 수업은, 질문 하나가 내가 가려던 곳이 아닌 곳으로 우리를 이끌고, 우리의 실수가 다음 수업의 출발점이 된 수업이었습니다.`, note: `the ones in which : the classes를 받는 관계구 / somewhere (that) I had not intended to go : 관계부사 생략 / become the starting point for : ~의 출발점이 되다` },
      { en: `A map drawn in advance is useful, but it cannot show the streets people actually live on.`, ko: `미리 그려 둔 지도는 쓸모가 있지만, 사람들이 실제로 살아가는 거리까지 보여 주지는 못합니다.`, note: `drawn in advance : 미리 그려진(과거분사구) / live on : ~에 살다 (전치사 on의 목적어 people)` },
      { en: `In the classroom, the detour was often the shortest road to understanding.`, ko: `교실에서는 계획에서 벗어난 우회로가 이해로 가는 가장 짧은 길인 경우가 많았습니다.`, note: `detour : 우회로, 돌아가는 길 / the shortest road to : ~로 가는 가장 짧은 길` }
    ],
    why: [
      `정답 — '미리 짠 직선(계획)'과 대비되는 '우회로(detour)'가 오히려 이해에 가장 빠른 길이었다는 비유입니다.`,
      `'실수를 하지 않도록 계획을 더 촘촘히'라는 것은 필자가 버린 생각과 같습니다.`,
      `정해진 순서대로 배우는 것이 빠르다는 말은 글의 내용과 반대입니다.`,
      `예정된 진도와 무관하게 일정하게 진행해야 한다는 것은 필자의 경험과 정반대입니다.`,
      `필자는 지도(계획)도 유용하다고 인정했으므로 '지도 없이', '언제나'는 지나친 비약입니다.`
    ],
    strategy: `밑줄 표현은 반드시 앞 문장의 비유와 묶어 읽으세요. 'a straight line(계획대로)'과 대비되는 'detour(예상 밖의 질문·실수)'를 찾고, 마지막에 'shortest road to understanding'으로 결론지어 줍니다. 비유가 나오면 바로 앞의 구체적 사례가 열쇠입니다.`
  }
]);
