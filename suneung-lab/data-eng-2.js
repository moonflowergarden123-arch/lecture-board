window.ENG_DATA = (window.ENG_DATA || []).concat([
  {
    id: 'e05',
    no: 5,
    type: '도표',
    typeName: '도표',
    topic: 'A시 공공도서관의 종이책·전자책 대출 추이',
    difficulty: '기본',
    timeSec: 70,
    direction: '다음 도표의 내용과 일치하지 않는 것은?',
    passage: [
      [
        `The chart below shows how many books were borrowed from public libraries in City A from 2021 to 2024.`,
        `The city's libraries lend both printed books and e-books.`
      ]
    ],
    chart: {
      title: 'A시 공공도서관 도서 대출 현황',
      unit: '만 권',
      labels: ['2021', '2022', '2023', '2024'],
      series: [
        { name: '종이책', color: '#2563EB', values: [120, 105, 98, 92] },
        { name: '전자책', color: '#94A3B8', values: [20, 28, 42, 55] }
      ]
    },
    options: [
      `Paper books were borrowed more often than e-books in every year shown.`,
      `E-book borrowing more than doubled between 2021 and 2024.`,
      `Total borrowing was lowest in 2022.`,
      `The difference between paper-book and e-book borrowing was widest in 2021.`,
      `In 2024, paper books made up less than half of all borrowing.`
    ],
    answer: 4,
    evidence: `2024년 종이책은 92만 권, 전자책은 55만 권으로 전체 147만 권 중 종이책이 약 62.6%(92÷147)를 차지합니다. '절반 미만(less than half)'이라는 ⑤는 도표와 일치하지 않습니다.`,
    explain: [
      { ko: `2021년: 종이책 120만 권, 전자책 20만 권 → 합계 140만 권, 차이 100만 권`, note: `막대의 높이가 아니라 '수치 라벨'을 먼저 읽으세요.` },
      { ko: `2022년: 종이책 105만 권, 전자책 28만 권 → 합계 133만 권, 차이 77만 권 (4년 중 합계가 가장 낮음)`, note: `'lowest'처럼 최고·최저를 묻는 표현은 모든 해의 합계를 더해 비교해야 합니다.` },
      { ko: `2023년: 종이책 98만 권, 전자책 42만 권 → 합계 140만 권, 차이 56만 권`, note: `전자책은 2021년 20만 권에서 2024년 55만 권으로 2.75배가 되어 'more than doubled'가 성립합니다.` },
      { ko: `2024년: 종이책 92만 권, 전자책 55만 권 → 합계 147만 권, 차이 37만 권`, note: `'전체에서 차지하는 비율'은 (부분 ÷ 합계)로 계산합니다. 92 ÷ 147 ≒ 0.626(62.6%).` },
      { ko: `두 해 사이의 차이(간격)는 2021년 100만 권으로 가장 넓고, 해가 갈수록 좁아집니다.`, note: `'widest'는 두 막대의 차이를 구해 비교합니다.` }
    ],
    why: [
      `일치 — 모든 해에서 종이책(120·105·98·92)이 전자책(20·28·42·55)보다 많습니다.`,
      `일치 — 전자책은 20만 권에서 55만 권으로 2배(40만 권)를 훌쩍 넘었습니다.`,
      `일치 — 합계는 140·133·140·147만 권으로 2022년이 가장 낮습니다.`,
      `일치 — 두 책의 차이는 100·77·56·37만 권으로 2021년이 가장 큽니다.`,
      `불일치(정답) — 2024년 종이책은 92만 권, 전체는 147만 권이므로 92÷147≒62.6%로 절반을 넘습니다.`
    ],
    strategy: `도표 문제는 선택지의 '숫자 표현(more than doubled, less than half, widest)'부터 표시하세요. 합계·차이·비율은 반드시 직접 계산합니다. 특히 비율 문제는 '부분 ÷ 합계'를 먼저 구해야 실수하지 않아요.`
  },
  {
    id: 'e06',
    no: 6,
    type: '일치',
    typeName: '일치·불일치',
    topic: '쇼핑카트의 탄생과 1947년의 작은 변화',
    difficulty: '기본',
    timeSec: 75,
    direction: '다음 글의 내용과 일치하지 않는 것은?',
    passage: [
      [
        `Before 1937, shoppers in American grocery stores carried their goods in hand baskets.`,
        `The first shopping cart was introduced by Sylvan Goldman, owner of a grocery chain in Oklahoma, who wanted his customers to buy more.`,
        `His early cart was a metal frame on wheels holding two wire baskets.`,
        `Customers, however, were slow to use it: men thought it was too feminine, and women said it reminded them of a baby carriage.`,
        `Goldman hired people to push the carts around his stores, and he offered them as a courtesy.`,
        `Within a few years, carts were common across the country.`,
        `One change came later: in 1947, an inventor named Orla Watson added a hinged back, allowing carts to nest inside one another.`,
        `That small idea made it possible for stores to keep hundreds of carts in a small space.`
      ]
    ],
    options: [
      `Sylvan Goldman owned a grocery chain in Oklahoma.`,
      `His first cart was a metal frame on wheels that held two wire baskets.`,
      `Some men thought the cart was too feminine, and some women said it reminded them of a baby carriage.`,
      `The hinged back added in 1947 let one cart carry twice as many goods as before.`,
      `Goldman hired people to push the carts in his stores so that shoppers would get used to them.`
    ],
    answer: 3,
    evidence: `1947년 Orla Watson이 붙인 경첩식 뒷문(a hinged back)은 카트를 서로 포개어 넣을 수 있게(nest inside one another) 해서 좁은 공간에 수백 대를 보관하게 해 준 것입니다. 적재량이 두 배가 되었다는 내용은 없습니다.`,
    explain: [
      { en: `Before 1937, shoppers in American grocery stores carried their goods in hand baskets.`, ko: `1937년 이전에는 미국 식료품점의 손님들이 바구니에 물건을 담아 손으로 들고 다녔습니다.`, note: `carry one's goods : 물건을 나르다` },
      { en: `The first shopping cart was introduced by Sylvan Goldman, owner of a grocery chain in Oklahoma, who wanted his customers to buy more.`, ko: `첫 쇼핑카트는 오클라호마의 식료품 체인점 주인이자 손님이 더 많이 사기를 바랐던 실번 골드먼이 선보였습니다.`, note: `be introduced by : ~에 의해 도입되다 / owner of ... : 동격 / who : 계속적 용법의 관계대명사 / want A to do` },
      { en: `His early cart was a metal frame on wheels holding two wire baskets.`, ko: `그의 초기 카트는 바퀴 달린 금속 틀에 철망 바구니 두 개를 얹은 모양이었습니다.`, note: `holding : 현재분사(능동) — 바구니를 담고 있는 틀을 설명` },
      { en: `Customers, however, were slow to use it: men thought it was too feminine, and women said it reminded them of a baby carriage.`, ko: `하지만 손님들은 좀처럼 쓰려 하지 않았습니다. 남성들은 너무 여성적이라고 생각했고, 여성들은 유모차가 떠오른다고 말했습니다.`, note: `be slow to do : 좀처럼 ~하지 않다 / remind A of B : A에게 B를 떠올리게 하다` },
      { en: `Goldman hired people to push the carts around his stores, and he offered them as a courtesy.`, ko: `골드먼은 사람들을 고용해 가게 안에서 카트를 밀고 다니게 했고, 카트를 호의로 제공했습니다.`, note: `hire A to do : A를 고용해 ~하게 하다 / as a courtesy : 호의로` },
      { en: `Within a few years, carts were common across the country.`, ko: `몇 년 안에 카트는 전국에서 흔한 것이 되었습니다.`, note: `within : ~ 이내에` },
      { en: `One change came later: in 1947, an inventor named Orla Watson added a hinged back, allowing carts to nest inside one another.`, ko: `변화는 나중에 찾아왔습니다. 1947년, 오를라 왓슨이라는 발명가가 경첩식 뒷문을 달아 카트를 서로 포개어 넣을 수 있게 했습니다.`, note: `a hinged back : 경첩 달린 뒷문 / allowing : 분사(결과) / nest : 포개다, 둥지를 틀다` },
      { en: `That small idea made it possible for stores to keep hundreds of carts in a small space.`, ko: `그 작은 아이디어 덕분에 가게들은 좁은 공간에 카트 수백 대를 보관할 수 있게 되었습니다.`, note: `make it possible for A to do : A가 ~하도록 가능하게 하다 (가목적어 it)` }
    ],
    why: [
      `일치 — 'owner of a grocery chain in Oklahoma'로 확인됩니다.`,
      `일치 — 'a metal frame on wheels holding two wire baskets'와 같습니다.`,
      `일치 — 남성과 여성의 반응을 그대로 옮긴 문장입니다.`,
      `불일치(정답) — 경첩식 뒷문은 '포개어 보관(nest inside one another)'을 가능하게 한 장치이며, 적재량이 두 배가 되었다는 말은 없습니다.`,
      `일치 — 'hired people to push the carts around his stores'에서 손님들이 카트에 익숙해지도록 한 것을 알 수 있습니다.`
    ],
    strategy: `일치·불일치 문제는 선택지의 '주어·숫자·효과'를 지문에서 그대로 찾아 대조하세요. ④처럼 지문에 없는 효과('twice as many goods')를 슬쩍 덧붙인 선택지가 불일치의 정답이 되는 경우가 많습니다.`
  },
  {
    id: 'e07',
    no: 7,
    type: '실용문',
    typeName: '실용문',
    topic: '청소년 환경 글쓰기 공모전 안내문',
    difficulty: '기본',
    timeSec: 75,
    direction: '다음 안내문의 내용과 일치하지 않는 것은?',
    passage: [],
    flyer: {
      org: '푸른마을 환경재단',
      title: '청소년 환경 글쓰기 공모전',
      badge: '참가 무료',
      rows: [
        ['참가 대상', '전국 중·고등학생'],
        ['공모 주제', '우리 동네의 기후 변화 — 내가 본 것, 내가 바꿀 것'],
        ['접수 기간', '2027년 1월 4일(월) ~ 2월 12일(금) 오후 6시'],
        ['제출 방법', 'A4 2장 이내, 한글 파일'],
        ['시상', '대상 1명(100만 원) · 최우수상 3명(각 30만 원) · 장려상 10명(각 5만 원)'],
        ['결과 발표', '2027년 2월 26일(금), 재단 누리집']
      ],
      notes: [
        '제출작은 본인의 순수 창작품이어야 하며, 다른 공모전 수상작은 제출할 수 없습니다.',
        '문의: 푸른마을 환경재단 사무국'
      ]
    },
    options: [
      `전국 중·고등학생이면 누구나 참가할 수 있다.`,
      `A4 2장 이내의 글을 한글 파일로 제출해야 한다.`,
      `대상 1명에게는 100만 원이 지급된다.`,
      `다른 공모전에서 상을 받은 작품도 이번 공모전에 제출할 수 있다.`,
      `결과는 2027년 2월 26일에 재단 누리집을 통해 발표된다.`
    ],
    answer: 3,
    evidence: `안내문 아래 주의 사항에 "다른 공모전 수상작은 제출할 수 없습니다"라고 분명히 적혀 있습니다. 나머지는 참가 대상·제출 방법·시상·결과 발표 항목과 모두 일치합니다.`,
    explain: [
      { ko: `참가 대상: '전국 중·고등학생' → ①은 일치합니다.`, note: `'누구나'라는 말이 있어도 대상 범위(전국 중·고등학생) 안이면 일치로 봅니다.` },
      { ko: `제출 방법: 'A4 2장 이내, 한글 파일' → ②는 일치합니다.`, note: `분량과 파일 형식을 한 번에 바꿔 말한 선택지입니다.` },
      { ko: `시상: 대상 1명에게 100만 원, 최우수상 3명 각 30만 원, 장려상 10명 각 5만 원 → ③은 일치합니다.`, note: `번호와 금액이 정확히 짝이 맞는지 확인하세요.` },
      { ko: `주의 사항: '본인의 순수 창작품이어야 하며, 다른 공모전 수상작은 제출할 수 없습니다.' → ④는 정반대이므로 일치하지 않습니다.`, note: `안내문의 '*' 표시 문장이 함정이 되는 경우가 많습니다.` },
      { ko: `결과 발표: '2027년 2월 26일(금), 재단 누리집' → ⑤는 일치합니다.`, note: `접수 마감일(2월 12일)과 발표일(2월 26일)을 바꿔 놓은 선택지에 주의하세요.` }
    ],
    why: [
      `일치 — 참가 대상은 '전국 중·고등학생'입니다.`,
      `일치 — 제출 방법은 'A4 2장 이내, 한글 파일'입니다.`,
      `일치 — 대상 1명에게 100만 원이 지급됩니다.`,
      `불일치(정답) — '다른 공모전 수상작은 제출할 수 없습니다'라고 명시되어 있습니다.`,
      `일치 — 결과는 2027년 2월 26일에 재단 누리집에 발표됩니다.`
    ],
    strategy: `실용문은 안내문의 '항목 이름 + 세부 조건(기한·금액·대상)'을 짝지어 확인하세요. 특히 별표(*)로 적힌 주의 사항과 날짜·숫자를 바꿔 놓은 선택지가 정답이 됩니다.`
  },
  {
    id: 'e08',
    no: 8,
    type: '어법',
    typeName: '어법',
    topic: '거리의 전차가 사라진 진짜 이유',
    difficulty: '표준',
    timeSec: 80,
    direction: '다음 글의 밑줄 친 부분 중, 어법상 틀린 것은?',
    passage: [
      [
        `At the beginning of the twentieth century, nearly every major city had a network of streetcars.`,
        `Yet within a few decades, rails {{1|were}} torn up to make room for cars.`,
        `Historians once explained the change as the natural result of a technology that had simply become obsolete.`,
        `More recent studies, however, show that a coalition of companies {{2|have}} worked for years to buy the streetcar lines and dismantle them.`,
        `Their goal was not to improve public transit but to sell cars and buses.`,
        `What this history suggests is that the "inevitable" decline of a public service {{3|is}} often far from inevitable.`,
        `When people believe that there was no alternative, they stop asking who {{4|benefited}} from the change.`,
        `Recovering the stories of such choices can help citizens see the future of their cities as something they, rather than hidden interests, {{5|are}} able to shape.`
      ]
    ],
    options: [
      `① were`,
      `② have`,
      `③ is`,
      `④ benefited`,
      `⑤ are`
    ],
    answer: 1,
    evidence: `②의 진짜 주어는 'a coalition of companies'로, 핵심 명사인 a coalition이 단수이므로 'has worked'가 되어야 합니다. of 뒤의 복수 명사 companies에 이끌리지 않도록 주의해야 합니다.`,
    explain: [
      { en: `At the beginning of the twentieth century, nearly every major city had a network of streetcars.`, ko: `20세기 초, 거의 모든 대도시에는 전차 노선망이 있었습니다.`, note: `at the beginning of ~ : ~ 초기에 / a network of : ~의 망` },
      { en: `Yet within a few decades, rails were torn up to make room for cars.`, ko: `그러나 수십 년 안에 전차 철로는 자동차 자리를 만들기 위해 뜯겨 나갔습니다.`, note: `① were torn up : 주어 rails(복수) + 수동태 → 맞음 / make room for : ~를 위해 자리를 비우다` },
      { en: `Historians once explained the change as the natural result of a technology that had simply become obsolete.`, ko: `역사가들은 한때 그 변화를 단순히 낡아 버린 기술의 자연스러운 결과로 설명했습니다.`, note: `explain A as B : A를 B로 설명하다 / had become : 대과거 / obsolete : 구식의` },
      { en: `More recent studies, however, show that a coalition of companies have worked for years to buy the streetcar lines and dismantle them.`, ko: `하지만 최근 연구들은 여러 기업의 연합이 전차 노선을 사들여 철거하기 위해 수년간 일해 왔다고 보여 줍니다.`, note: `② have worked : 주어 a coalition(단수) → has worked가 되어야 함 (틀림) / a coalition of : ~의 연합` },
      { en: `Their goal was not to improve public transit but to sell cars and buses.`, ko: `그들의 목표는 대중교통을 개선하는 것이 아니라 자동차와 버스를 파는 것이었습니다.`, note: `not A but B : A가 아니라 B` },
      { en: `What this history suggests is that the "inevitable" decline of a public service is often far from inevitable.`, ko: `이 역사가 시사하는 바는, 공공 서비스의 '불가피한' 쇠퇴가 실제로는 불가피한 것과 거리가 멀다는 것입니다.`, note: `③ is : 주어 the decline(단수) + 동사 is → 맞음 / What S V : 주어절 / be far from ~ : 전혀 ~이 아니다` },
      { en: `When people believe that there was no alternative, they stop asking who benefited from the change.`, ko: `사람들이 다른 선택지가 없었다고 믿으면, 그 변화로 누가 이익을 보았는지는 더 이상 묻지 않습니다.`, note: `④ benefited : 관계대명사 who가 benefited의 주어 → 과거형 맞음 / no alternative : 대안이 없는` },
      { en: `Recovering the stories of such choices can help citizens see the future of their cities as something they, rather than hidden interests, are able to shape.`, ko: `이런 선택들의 이야기를 되살리는 것은 시민들이 자기 도시의 미래를, 숨은 이익 집단이 아니라 자기 자신이 빚어 낼 수 있는 무언가로 보도록 돕습니다.`, note: `⑤ are : 주어 they에 호응 → 맞음 / 동명사 주어 Recovering / help A (to) do / something (that) they are able to shape : 관계대명사 생략` }
    ],
    why: [
      `맞음 — 주어 rails(복수)에 were가 호응하고, 수동태 'be torn up'도 적절합니다.`,
      `틀림(정답) — 진짜 주어는 a coalition(단수)이므로 has worked가 되어야 합니다. of 뒤 companies에 끌리면 안 됩니다.`,
      `맞음 — 주어 the decline(단수)에 is가 호응합니다.`,
      `맞음 — 관계대명사 who가 benefited의 주어이므로 주격 who + 과거형 benefited가 맞습니다.`,
      `맞음 — 주어 they에 are, 'be able to shape' 구조 모두 적절합니다.`
    ],
    strategy: `어법은 '주어-동사 수의 일치'부터 의심하세요. ②번은 가까이 보이는 companies(복수)에 눈이 가지만 진짜 주어는 a coalition(단수)입니다. 'a group of / a series of / a number of'가 나오면 of 뒤가 아니라 앞의 핵심 명사를 보세요.`
  }
]);
