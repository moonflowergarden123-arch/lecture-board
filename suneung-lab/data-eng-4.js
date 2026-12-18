window.ENG_DATA = (window.ENG_DATA || []).concat([
  {
    id: 'e13',
    no: 13,
    type: '순서',
    typeName: '글의 순서',
    topic: '정찰제 가격표가 쇼핑을 바꾼 과정',
    difficulty: '표준',
    timeSec: 75,
    direction: '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
    passage: [
      [
        `In the nineteenth century, most goods were sold by shopkeepers who knew their customers and set prices according to who was buying.`
      ]
    ],
    blocks: [
      { label: '(A)', text: `Displaying a fixed price made buying less personal, but it also allowed customers to compare goods without asking for help. Some merchants resisted, arguing that regular customers deserved special terms.` },
      { label: '(B)', text: `One of the first changes to this practice came from the fixed price tag, which appeared in a Paris department store in the 1850s. Instead of bargaining, every shopper saw the same number on the same item.` },
      { label: '(C)', text: `Before long, however, shops found that a price visible to all drew more people through the door, and the practice spread to other cities and smaller stores.` }
    ],
    options: [
      `(A) – (B) – (C)`,
      `(A) – (C) – (B)`,
      `(B) – (A) – (C)`,
      `(B) – (C) – (A)`,
      `(C) – (A) – (B)`
    ],
    answer: 2,
    evidence: `도입문의 'set prices according to who was buying(손님에 따라 값을 정하던 관행)'을 (B)의 'this practice'가 받으므로 (B)가 먼저입니다. (A)는 (B)의 'fixed price tag'에 대한 반응이고, (C)의 'however'가 (A)의 'merchants resisted'를 이어받아 마무리합니다.`,
    explain: [
      { en: `In the nineteenth century, most goods were sold by shopkeepers who knew their customers and set prices according to who was buying.`, ko: `19세기에는 대부분의 물건이 손님을 알고 손님에 따라 값을 정하던 상인들에 의해 팔렸습니다.`, note: `도입문 — '손님별로 값을 다르게 매기던 관행'이 글의 출발점` },
      { en: `One of the first changes to this practice came from the fixed price tag, which appeared in a Paris department store in the 1850s. Instead of bargaining, every shopper saw the same number on the same item.`, ko: `이 관행에 생긴 첫 변화 중 하나는 1850년대 파리의 한 백화점에 등장한 정찰 가격표였습니다. 흥정 대신 모든 손님이 같은 물건에서 같은 숫자를 보았습니다.`, note: `(B) — 'this practice'가 도입문의 가격 책정 관행을 받고, 'fixed price tag'로 새 개념을 소개하므로 첫 조각` },
      { en: `Displaying a fixed price made buying less personal, but it also allowed customers to compare goods without asking for help. Some merchants resisted, arguing that regular customers deserved special terms.`, ko: `정찰 가격을 내거는 것은 구매를 덜 개인적으로 만들었지만, 손님이 도움을 청하지 않고도 물건을 비교할 수 있게 해 주기도 했습니다. 어떤 상인들은 단골에게 특별한 조건을 줘야 한다며 반발했습니다.`, note: `(A) — (B)의 'fixed price'(=Displaying a fixed price)를 받아 장점과 'resisted'라는 반응을 제시` },
      { en: `Before long, however, shops found that a price visible to all drew more people through the door, and the practice spread to other cities and smaller stores.`, ko: `하지만 얼마 지나지 않아, 모두에게 보이는 가격이 사람들을 더 많이 매장 안으로 끌어들인다는 것을 상점들은 알게 되었고, 그 관행은 다른 도시와 작은 가게로 퍼졌습니다.`, note: `(C) — 'however'로 (A)의 반발을 뒤집고 'spread'로 글을 맺음` }
    ],
    why: [
      `(A)가 먼저 오면 'Displaying a fixed price'가 무엇을 가리키는지 앞에서 설명되지 않습니다.`,
      `(A) 뒤에 (C)가 오면 'this practice'가 도입문과 바로 이어지지 못합니다.`,
      `정답 — (B)에서 정찰 가격표를 소개하고 → (A)에서 그 영향과 반발을 보여 준 뒤 → (C)에서 'however'로 반전하며 확산으로 마무리합니다.`,
      `(B)-(C) 사이에 반발('resisted')에 대한 대응이 없으므로 'however'가 어색해집니다.`,
      `(C)가 먼저 오면 'Before long, however'가 가리킬 앞 내용이 없습니다.`
    ],
    strategy: `글의 순서는 첫 문장의 '지시어·접속어'를 결정적 단서로 쓰세요. (B)의 'this practice'는 도입문의 '손님별 가격 책정'을 받는 첫 조각이고, (A)는 'A fixed price tag'에 반응하며, (C)의 'however'와 'spread'가 (A)의 'resisted'를 받아 마무리합니다.`
  },
  {
    id: 'e14',
    no: 14,
    type: '삽입',
    typeName: '문장 삽입',
    topic: '도시 나무가 주는 그늘의 가치',
    difficulty: '표준',
    timeSec: 80,
    direction: '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?',
    box: `So does the shade it casts: people on tree-lined streets walk more and spend more time outdoors.`,
    passage: [
      [
        `City trees are often praised for their beauty, but their practical value is far greater.`,
        `In summer, a single mature tree can cool the air beneath it by as much as ten degrees. {{ins:1}}`,
        `In neighborhoods with few trees, however, temperatures can be several degrees higher than in nearby parks. {{ins:2}}`,
        `These hotter blocks tend to be the same ones where residents can least afford air conditioning. {{ins:3}}`,
        `Planners now call this pattern the urban heat island effect, and many cities are setting tree-planting targets to address it. {{ins:4}}`,
        `Yet planting must be done carefully: young trees need water for years before they provide real shade. {{ins:5}}`
      ]
    ],
    options: ['①', '②', '③', '④', '⑤'],
    answer: 0,
    evidence: `<보기>의 'So does the shade it casts'는 바로 앞의 'cool the air beneath it~'라는 효과를 '그늘이 주는 효과도 마찬가지'라고 이어받는 표현입니다. 또 뒤의 'In neighborhoods with few trees, however'와도 잘 대비되므로 ① 자리가 가장 적절합니다.`,
    explain: [
      { en: `City trees are often praised for their beauty, but their practical value is far greater.`, ko: `도시의 나무는 흔히 아름다움 때문에 칭송받지만, 실제 가치는 훨씬 큽니다.`, note: `be praised for : ~로 칭찬받다 / practical value : 실용적 가치` },
      { en: `In summer, a single mature tree can cool the air beneath it by as much as ten degrees.`, ko: `여름에 다 자란 나무 한 그루는 그 아래 공기를 무려 10도나 식힐 수 있습니다.`, note: `mature : 다 자란 / beneath : ~ 아래 / as much as : 무려 ~만큼` },
      { en: `In neighborhoods with few trees, however, temperatures can be several degrees higher than in nearby parks.`, ko: `하지만 나무가 거의 없는 동네는 근처 공원보다 기온이 몇 도 더 높을 수 있습니다.`, note: `few trees : 나무가 거의 없는 / several degrees higher : 몇 도 더 높은` },
      { en: `These hotter blocks tend to be the same ones where residents can least afford air conditioning.`, ko: `이런 더운 구역은 주민들이 냉방을 감당하기 가장 어려운 곳과 같은 경우가 많습니다.`, note: `the same ones where : the same ~ that/where 구문 / least afford : 감당하기 가장 힘든` },
      { en: `Planners now call this pattern the urban heat island effect, and many cities are setting tree-planting targets to address it.`, ko: `계획가들은 이제 이 양상을 도시 열섬 효과라고 부르며, 많은 도시가 이를 해결하기 위해 식수 목표를 세우고 있습니다.`, note: `urban heat island effect : 도시 열섬 효과 / set targets : 목표를 세우다 / address : 해결하다` },
      { en: `Yet planting must be done carefully: young trees need water for years before they provide real shade.`, ko: `하지만 식수는 신중히 해야 합니다. 어린나무가 실제 그늘을 제공하기까지는 수년간 물이 필요하기 때문입니다.`, note: `be done carefully : 신중히 행해져야 한다 / before : ~하기 전까지` }
    ],
    why: [
      `정답 — 'So does the shade it casts'가 바로 앞 'cool the air beneath it'를 이어받고, 뒤의 'In neighborhoods with few trees, however'와도 대조가 자연스럽습니다.`,
      `② 앞 문장은 '나무가 없는 동네'의 기온 이야기라 '그늘의 효과'를 받기 어렵습니다.`,
      `③ 앞 문장은 '냉방을 감당하기 어려운 주민' 이야기여서 그늘이 주는 산책·야외 활동과 이어지지 않습니다.`,
      `④ 앞 문장은 '도시 열섬 효과'라는 개념 정리여서 'So does ~'가 가리킬 앞말이 없습니다.`,
      `⑤ 앞 문장은 '어린나무에 물이 필요하다'는 주의점이므로, <보기>의 긍정적 효과와 연결되지 않습니다.`
    ],
    strategy: `문장 삽입은 <보기>의 '지시어·연결어'에서 출발하세요. 'So does the shade it casts'는 앞의 'cool the air'라는 효과를 이어받는 표현이고, 뒤의 'In neighborhoods with few trees, however'가 그 이점이 없는 경우로 자연스럽게 반전됩니다. ① 자리 말고는 'So does'가 가리킬 앞말이 없어요.`
  },
  {
    id: 'e15',
    no: 15,
    type: '요약',
    typeName: '요약문 완성',
    topic: '도시 새들의 높아진 노랫소리와 그 대가',
    difficulty: '도전',
    timeSec: 85,
    direction: '다음 글의 요약문에서 (A), (B)에 들어갈 말로 가장 적절한 것은?',
    passage: [
      [
        `Birds in noisy cities sing at a higher pitch than birds of the same species living in quiet forests.`,
        `One might expect this shift to be a clever adaptation, but recent research suggests that it may come at a cost.`,
        `High-pitched songs travel shorter distances and are less effective at attracting mates, and females appear to prefer the lower songs of rural males.`,
        `The change, then, is less a solution than a compromise: city birds manage to be heard, but at the price of being less attractive.`
      ]
    ],
    summary: `Urban noise forces some city birds to sing at a higher pitch, which helps them (A) __________. However, this shift (B) __________.`,
    options: [
      `(A) attract more mates\n(B) makes their songs travel farther`,
      `(A) be heard above the noise\n(B) reduces their appeal to mates`,
      `(A) find quieter nesting sites\n(B) lowers their body temperature`,
      `(A) imitate other species\n(B) is limited to young males`,
      `(A) sing longer songs\n(B) has little effect on females`
    ],
    answer: 1,
    evidence: `지문 마지막 문장의 "city birds manage to be heard, but at the price of being less attractive"가 요약문의 두 빈칸을 그대로 바꿔 말한 것입니다. (A) be heard above the noise, (B) reduces their appeal to mates.`,
    explain: [
      { en: `Birds in noisy cities sing at a higher pitch than birds of the same species living in quiet forests.`, ko: `소음이 심한 도시의 새들은 조용한 숲에 사는 같은 종의 새들보다 더 높은 음높이로 노래합니다.`, note: `at a higher pitch : 더 높은 음높이로 / living in : 현재분사구` },
      { en: `One might expect this shift to be a clever adaptation, but recent research suggests that it may come at a cost.`, ko: `이런 변화를 영리한 적응이라고 기대할 만하지만, 최근 연구는 그것이 대가를 수반할 수 있다고 보여 줍니다.`, note: `expect A to be B : A가 B라고 기대하다 / come at a cost : 대가를 치르다` },
      { en: `High-pitched songs travel shorter distances and are less effective at attracting mates, and females appear to prefer the lower songs of rural males.`, ko: `높은 음의 노래는 더 짧은 거리만 전달되고 짝을 끄는 데 덜 효과적이며, 암컷들은 시골 수컷의 낮은 노래를 더 선호하는 듯합니다.`, note: `be effective at -ing : ~하는 데 효과적이다 / appear to prefer : ~을 선호하는 듯하다` },
      { en: `The change, then, is less a solution than a compromise: city birds manage to be heard, but at the price of being less attractive.`, ko: `그러므로 이 변화는 해결책이라기보다 타협입니다. 도시의 새들은 소리가 들리게 하는 데는 성공하지만, 덜 매력적이 되는 대가를 치르는 것입니다.`, note: `less A than B : A라기보다 B / manage to do : 가까스로 ~해 내다 / at the price of : ~의 대가로` }
    ],
    why: [
      `지문은 높은 노래가 짝을 끄는 데 '덜 효과적'이라고 했고, 전달 거리도 '더 짧다'고 했으므로 (A)·(B) 모두 반대입니다.`,
      `정답 — 'manage to be heard' → (A) be heard above the noise, 'less attractive' → (B) reduces their appeal to mates.`,
      `둥지를 옮긴다거나 체온이 낮아진다는 내용은 글에 없습니다.`,
      `다른 종을 흉내 낸다거나 어린 수컷에게만 나타난다는 말도 없습니다.`,
      `노래가 길어진다는 내용은 없으며, 암컷은 오히려 낮은 노래를 선호한다고 했습니다.`
    ],
    strategy: `요약문은 지문의 '핵심 두 문장'을 그대로 옮긴 것입니다. 'manage to be heard' → (A) be heard above the noise, 'at the price of being less attractive' → (B) reduces their appeal to mates. 'less a solution than a compromise' 같은 대조 표현이 두 빈칸의 방향을 결정합니다.`
  },
  {
    id: 'e16',
    no: 16,
    type: '장문',
    typeName: '장문 독해',
    topic: '식물에게 무엇이든 주던 소년이 기다림을 배우다',
    difficulty: '도전',
    timeSec: 100,
    direction: '윗글의 제목으로 가장 적절한 것은?',
    passage: [
      [
        `When Elias was fourteen, he found a job at the old botanical garden on the edge of town.`,
        `His first task was to look after a rare plant that the head gardener kept in a small glass house.`,
        `The plant had not flowered for six years, and Elias was determined to change that.`,
        `Every morning he watered it, fed it with the richest soil he could find, and turned the lamp closer to its leaves.`,
        `The leaves grew broad and thick, yet no flower appeared.`,
        `After a few weeks, the plant began to droop and then turned yellow.`
      ],
      [
        `The head gardener, a quiet woman named Mrs. Han, placed a hand on Elias's shoulder and said, "You gave it everything except time. A plant doesn't bloom when it is fed; it blooms when its roots are ready."`,
        `At first Elias was disappointed, but he began to think about what she meant.`,
        `The next spring, he did very little.`,
        `He watered the plant sparingly, left it alone in the corner of the glass house, and watched.`,
        `In early May, a small white flower opened on its thin stem.`,
        `Elias learned that some things grow not because we push them, but because we let their roots reach deeper.`
      ]
    ],
    options: [
      `A Guide to Fast Gardening`,
      `The Rarest Flower in the Garden`,
      `How to Build a Glass House`,
      `The Patience That Grows Underground`,
      `A Gardener's Busy Morning`
    ],
    answer: 3,
    evidence: `소설은 Elias가 '무엇이든 더 주는 것'에서 '기다려 주는 것'으로 바뀌는 과정을 보여 주고, 마지막 문장에서 "some things grow not because we push them, but because we let their roots reach deeper"라고 교훈을 맺습니다. 이 교훈을 담은 제목은 ④입니다.`,
    explain: [
      { en: `When Elias was fourteen, he found a job at the old botanical garden on the edge of town.`, ko: `엘리아스는 열네 살 때 마을 외곽의 오래된 식물원에서 일자리를 구했습니다.`, note: `on the edge of : ~ 외곽에, 가장자리에` },
      { en: `His first task was to look after a rare plant that the head gardener kept in a small glass house.`, ko: `그의 첫 임무는 원장 정원사가 작은 유리 온실에 두고 기르는 희귀한 식물을 돌보는 것이었습니다.`, note: `look after : 돌보다 / that : 목적격 관계대명사 / glass house : 유리 온실` },
      { en: `The plant had not flowered for six years, and Elias was determined to change that.`, ko: `그 식물은 6년 동안 꽃을 피우지 못했고, 엘리아스는 그것을 바꾸기로 마음먹었습니다.`, note: `had not flowered : 과거완료(대과거) / be determined to do : ~하기로 결심하다` },
      { en: `Every morning he watered it, fed it with the richest soil he could find, and turned the lamp closer to its leaves.`, ko: `매일 아침 그는 물을 주고, 구할 수 있는 가장 기름진 흙으로 거름을 주고, 등불을 잎 가까이 돌려놓았습니다.`, note: `feed A with B : A에게 B를 주다 / the richest (that) he could find : 최상급 + 관계대명사 생략` },
      { en: `The leaves grew broad and thick, yet no flower appeared.`, ko: `잎은 넓고 두껍게 자랐지만 꽃은 보이지 않았습니다.`, note: `grow + 형용사 : ~하게 자라다 / yet : 그러나` },
      { en: `After a few weeks, the plant began to droop and then turned yellow.`, ko: `몇 주가 지나자 식물은 축 늘어지기 시작하다가 누렇게 변했습니다.`, note: `begin to do : ~하기 시작하다 / droop : 축 늘어지다 / turn yellow : 누렇게 변하다` },
      { en: `The head gardener, a quiet woman named Mrs. Han, placed a hand on Elias's shoulder and said, "You gave it everything except time. A plant doesn't bloom when it is fed; it blooms when its roots are ready."`, ko: `원장 정원사인 한 여사는 조용히 엘리아스의 어깨에 손을 얹고 말했습니다. "너는 시간 말고는 모든 걸 준 셈이구나. 식물은 거름을 받을 때 꽃을 피우는 게 아니라, 뿌리가 준비될 때 피운단다."`, note: `a quiet woman named Mrs. Han : 동격 / except : ~을 빼고 / bloom : 꽃을 피우다` },
      { en: `At first Elias was disappointed, but he began to think about what she meant.`, ko: `처음에 엘리아스는 실망했지만, 그 말의 뜻을 곱씹기 시작했습니다.`, note: `At first : 처음에는 / what she meant : 그녀가 의미한 것(명사절)` },
      { en: `The next spring, he did very little.`, ko: `이듬해 봄, 그는 거의 아무것도 하지 않았습니다.`, note: `very little : 거의 아무것도(부정적 의미의 little)` },
      { en: `He watered the plant sparingly, left it alone in the corner of the glass house, and watched.`, ko: `그는 물을 적게 주고, 유리 온실 구석에 식물을 혼자 내버려 둔 채 지켜보았습니다.`, note: `sparingly : 적게, 소량으로 / leave A alone : A를 혼자 내버려 두다` },
      { en: `In early May, a small white flower opened on its thin stem.`, ko: `5월 초, 가느다란 줄기 위에 작은 흰 꽃 한 송이가 피었습니다.`, note: `In early May : 5월 초에 / stem : 줄기` },
      { en: `Elias learned that some things grow not because we push them, but because we let their roots reach deeper.`, ko: `엘리아스는 어떤 것들은 우리가 밀어붙여서가 아니라, 뿌리가 더 깊이 뻗도록 내버려 두기 때문에 자란다는 것을 배웠습니다.`, note: `not because A but because B : A 때문이 아니라 B 때문 / let A do : A가 ~하게 하다 / reach deeper : 더 깊이 뻗다` }
    ],
    why: [
      `'빠른 정원 가꾸기'는 엘리아스가 처음에 실패한 방식(무엇이든 더 주기)과 같아 글의 교훈과 반대입니다.`,
      `'정원에서 가장 희귀한 꽃'은 사건의 소재일 뿐, 인물이 배운 변화·교훈을 담지 못합니다.`,
      `'유리 온실 짓는 법'은 글의 중심 내용과 관계없습니다.`,
      `정답 — '땅속에서 자라는 인내'는 보이지 않는 뿌리(시간과 기다림)가 꽃을 피운다는 마지막 문장의 교훈을 시적으로 담아냅니다.`,
      `'정원사의 바쁜 아침'은 중간의 어느 장면일 뿐 전체 주제를 대표하지 못합니다.`
    ],
    strategy: `장문 독해는 '인물의 변화'와 '마지막 문장의 교훈'을 축으로 잡으세요. 엘리아스는 '무엇이든 더 주기'에서 '기다려 주기'로 변했고, 글은 'roots reach deeper'라는 비유로 주제를 맺습니다. 제목은 사건을 나열한 것이 아니라 이 교훈을 담은 것을 골라야 합니다.`
  }
]);
