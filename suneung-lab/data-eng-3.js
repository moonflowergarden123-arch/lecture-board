window.ENG_DATA = (window.ENG_DATA || []).concat([
  {
    id: 'e09',
    no: 9,
    type: '어휘',
    typeName: '어휘',
    topic: '도시의 열섬과 나무 그늘',
    difficulty: '표준',
    timeSec: 80,
    direction: '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 않은 것은?',
    passage: [
      [
        `On a summer afternoon, a city street can be several degrees hotter than a nearby park.`,
        `Concrete and asphalt {{1|absorb}} heat during the day and release it slowly at night, keeping the streets warm long after sunset.`,
        `Trees, by contrast, cool the air in two ways: they {{2|provide}} shade, and they release water vapor through their leaves.`,
        `City planners now treat shade as essential {{3|infrastructure}} rather than decoration.`,
        `Some neighborhoods, however, still have few trees, often because earlier policies {{4|expanded}} planting in certain districts.`,
        `Planting programs aim to correct this imbalance by giving priority to the hottest areas.`,
        `In the long run, such projects are less about beauty than about {{5|safety}}, since heat waves kill more people than any other weather event in many countries.`
      ]
    ],
    options: [
      `① absorb`,
      `② provide`,
      `③ infrastructure`,
      `④ expanded`,
      `⑤ safety`
    ],
    answer: 3,
    evidence: `"still have few trees"와 "correct this imbalance(이 불균형을 바로잡으려 한다)"가 단서입니다. 나무가 거의 없는 동네가 생긴 이유라면 이전 정책은 식재를 '줄였거나 소홀히 한' 것이어야 하므로, 'expanded(확대했다)'는 문맥과 정반대입니다.`,
    explain: [
      { en: `On a summer afternoon, a city street can be several degrees hotter than a nearby park.`, ko: `여름 오후, 도시의 거리는 근처 공원보다 몇 도나 더 뜨거울 수 있습니다.`, note: `several degrees : 몇 도 / 비교급 hotter than` },
      { en: `Concrete and asphalt absorb heat during the day and release it slowly at night, keeping the streets warm long after sunset.`, ko: `콘크리트와 아스팔트는 낮 동안 열을 흡수하고 밤에 천천히 방출해, 해가 진 뒤에도 한참 거리를 따뜻하게 유지합니다.`, note: `① absorb : 흡수하다 — 열을 '흡수'해 밤에 '방출'한다는 대조가 자연스러움 / keeping : 분사(결과)` },
      { en: `Trees, by contrast, cool the air in two ways: they provide shade, and they release water vapor through their leaves.`, ko: `반면에 나무는 두 가지 방식으로 공기를 식힙니다. 그늘을 제공하고, 잎을 통해 수증기를 내보냅니다.`, note: `② provide : 제공하다 — 'provide shade'는 자연스러운 결합 / by contrast : 대조적으로 / water vapor : 수증기` },
      { en: `City planners now treat shade as essential infrastructure rather than decoration.`, ko: `도시 계획가들은 이제 그늘을 장식이 아니라 필수 기반 시설로 다룹니다.`, note: `③ infrastructure : 기반 시설 — '장식이 아니라 필수 기반 시설'이라는 대조에 알맞음 / treat A as B` },
      { en: `Some neighborhoods, however, still have few trees, often because earlier policies expanded planting in certain districts.`, ko: `하지만 어떤 동네는 여전히 나무가 거의 없는데, 흔히 이전 정책이 특정 지역의 식재를 확대했기 때문입니다.`, note: `④ expanded : 확대하다 — 문맥상 '줄였다/소홀히 했다'가 와야 하므로 부적절 / have few trees : 나무가 거의 없다` },
      { en: `Planting programs aim to correct this imbalance by giving priority to the hottest areas.`, ko: `식재 사업은 가장 뜨거운 지역에 우선순위를 두어 이 불균형을 바로잡으려 합니다.`, note: `aim to do : ~하려 하다 / give priority to : ~에 우선순위를 두다 / imbalance : 불균형` },
      { en: `In the long run, such projects are less about beauty than about safety, since heat waves kill more people than any other weather event in many countries.`, ko: `장기적으로 이런 사업은 미관이라기보다 안전의 문제입니다. 많은 나라에서 폭염이 다른 어떤 기상 현상보다 많은 사람을 죽음에 이르게 하기 때문입니다.`, note: `⑤ safety : 안전 — 뒤 문장의 '폭염으로 인한 사망'이 안전과 연결됨 / less A than B : A라기보다 B / since : 이유의 접속사` }
    ],
    why: [
      `적절 — 콘크리트와 아스팔트가 낮에 열을 흡수하고 밤에 방출한다는 흐름이 자연스럽습니다.`,
      `적절 — 나무가 그늘을 '제공한다'는 표현은 문맥에 잘 맞습니다.`,
      `적절 — 그늘을 장식이 아닌 '필수 기반 시설'로 본다는 대조가 알맞습니다.`,
      `부적절(정답) — 나무가 적은 동네가 생긴 까닭이므로 이전 정책은 식재를 줄였거나 소홀히 했어야 합니다. 'expanded(확대했다)'는 방향이 정반대입니다.`,
      `적절 — 폭염으로 인한 사망을 언급한 뒤이므로 '미관보다 안전'이라는 말이 자연스럽습니다.`
    ],
    strategy: `어휘 문제는 단어 자체가 아니라 '앞뒤 문장의 방향'을 봅니다. ④는 뒤 문장 'still have few trees', 'correct this imbalance'가 결정적 단서예요. 나무가 적은 동네가 생긴 이유라면 이전 정책은 식재를 늘린 게 아니라 줄였어야 합니다.`
  },
  {
    id: 'e10',
    no: 10,
    type: '지칭',
    typeName: '지칭 추론',
    topic: '할아버지가 주신 씨앗 상자',
    difficulty: '기본',
    timeSec: 65,
    direction: '다음 글에서 밑줄 친 (A)가 가리키는 대상으로 적절한 것은?',
    passage: [
      [
        `Last winter, my grandfather gave me a small wooden box filled with seeds.`,
        `On each packet he had written the name of a flower in pencil.`,
        `{{A|It}} stayed on my desk for weeks before I finally opened the lid.`,
        `The first spring I planted half the seeds in a row along the fence, but only a few came up.`,
        `My grandfather laughed when I told him and said the soil there was too heavy for such tiny seeds.`,
        `The next year, I mixed sand into the ground before planting the rest, and the row filled with color.`
      ]
    ],
    options: [
      `the seeds`,
      `the flower name`,
      `the wooden box`,
      `the pencil`,
      `the fence`
    ],
    answer: 2,
    evidence: `(A) It은 단수 사물을 받으며, 뒤에 "opened the lid(뚜껑을 열었다)"가 이어집니다. 뚜껑이 있는 대상은 'a small wooden box'이므로 ③입니다.`,
    explain: [
      { en: `Last winter, my grandfather gave me a small wooden box filled with seeds.`, ko: `지난겨울 할아버지께서 씨앗이 가득 든 작은 나무 상자를 주셨습니다.`, note: `filled with : ~로 채워진(과거분사구) — a small wooden box 수식` },
      { en: `On each packet he had written the name of a flower in pencil.`, ko: `할아버지는 씨앗 봉지마다 연필로 꽃 이름을 적어 두셨습니다.`, note: `each packet : 봉지 하나하나 / had written : 대과거` },
      { en: `It stayed on my desk for weeks before I finally opened the lid.`, ko: `그것은 내 책상 위에 몇 주 동안 놓여 있다가, 마침내 내가 뚜껑을 열었습니다.`, note: `(A) It : a small wooden box를 받는 대명사 / lid : 뚜껑` },
      { en: `The first spring I planted half the seeds in a row along the fence, but only a few came up.`, ko: `첫 봄에 나는 울타리를 따라 씨앗의 절반을 한 줄로 심었지만, 싹이 난 것은 몇 개뿐이었습니다.`, note: `The first spring : 시간의 부사구(관계부사 when 생략) / in a row : 줄지어 / come up : 싹이 트다` },
      { en: `My grandfather laughed when I told him and said the soil there was too heavy for such tiny seeds.`, ko: `할아버지는 내 이야기를 듣고 웃으시더니, 그곳의 흙은 그렇게 작은 씨앗을 심기에는 너무 무겁다고 말씀하셨습니다.`, note: `too + 형 + for : ~하기에는 너무 ~한 / such tiny seeds : such + 형 + 복수 명사` },
      { en: `The next year, I mixed sand into the ground before planting the rest, and the row filled with color.`, ko: `이듬해 나는 나머지를 심기 전에 흙에 모래를 섞었고, 그 줄은 색으로 가득 찼습니다.`, note: `mix A into B : A를 B에 섞다 / before -ing : ~하기 전에 / the rest : 나머지` }
    ],
    why: [
      `the seeds(씨앗)는 복수이고, 뚜껑(lid)이 없어 'opened the lid'와 이어지지 않습니다.`,
      `the flower name(꽃 이름)은 연필로 쓴 글자에 불과해 책상 위에 몇 주 동안 놓여 있을 대상이 아닙니다.`,
      `정답 — (A) It은 'a small wooden box'를 받으며, 바로 뒤의 'opened the lid(뚜껑을 열었다)'가 이를 뒷받침합니다.`,
      `the pencil은 글을 쓰는 데 잠깐 쓰였을 뿐, 앞 뒤 문장의 흐름과 맞지 않습니다.`,
      `the fence는 4번 문장에 나오는 장소일 뿐, '뚜껑'이 없습니다.`
    ],
    strategy: `지칭 추론은 대명사 바로 뒤의 '행동·형태'가 단서입니다. (A) It 뒤에 '내 책상 위에 두었다', '뚜껑(lid)을 열었다'가 이어지므로 씨앗이 아니라 '나무 상자'를 가리킵니다. 대명사가 받는 명사 중 같은 성질(단수·사물)을 찾고, 다음 절의 동사와 자연스럽게 이어지는지 확인하세요.`
  },
  {
    id: 'e11',
    no: 11,
    type: '빈칸',
    typeName: '빈칸 추론',
    topic: '아무것도 하지 않는 시간이 창의성을 키운다',
    difficulty: '표준',
    timeSec: 90,
    direction: '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?',
    passage: [
      [
        `Modern schools and workplaces tend to fill every empty moment with a task or a screen.`,
        `Yet researchers who study creativity have found that people often make their most original connections after a period of doing nothing in particular.`,
        `When the mind is left unoccupied, it does not stop working; instead, it begins to wander among ideas that have recently been stored, comparing them in ways that focused effort rarely permits.`,
        `The problem is not that we are lazy but that we have come to believe every minute must be productive.`,
        `To make room for new ideas, then, we may need to protect moments in which we appear to be __________.`
      ]
    ],
    options: [
      `chasing a deadline`,
      `idle on purpose`,
      `sticking to a schedule`,
      `testing new methods`,
      `making every minute count`
    ],
    answer: 1,
    evidence: `앞 문장에서 'doing nothing in particular', 'the mind is left unoccupied'라고 한 점을 되받아, 겉보기에는 아무것도 하지 않는 듯한 시간을 일부러 지켜 내자는 뜻이므로 'idle on purpose'가 가장 적절합니다.`,
    explain: [
      { en: `Modern schools and workplaces tend to fill every empty moment with a task or a screen.`, ko: `요즘 학교와 직장은 빈틈없는 순간마다 과제나 화면으로 채우는 경향이 있습니다.`, note: `tend to do : ~하는 경향이 있다 / fill A with B : A를 B로 채우다` },
      { en: `Yet researchers who study creativity have found that people often make their most original connections after a period of doing nothing in particular.`, ko: `하지만 창의성을 연구하는 연구자들은 사람들이 특별히 아무것도 하지 않는 시간을 보낸 뒤에 가장 독창적인 연결을 자주 만들어 낸다는 사실을 발견했습니다.`, note: `who : 주격 관계대명사 / make connections : 연결을 짓다 / in particular : 특별히` },
      { en: `When the mind is left unoccupied, it does not stop working; instead, it begins to wander among ideas that have recently been stored, comparing them in ways that focused effort rarely permits.`, ko: `마음이 비어 있게 놓이면 일을 멈추는 것이 아니라, 최근에 저장된 생각들 사이를 떠돌기 시작하며, 집중된 노력으로는 좀처럼 허락되지 않는 방식으로 그것들을 비교합니다.`, note: `be left p.p. : 그대로 놓이다 / wander : 떠돌다 / comparing : 분사(부대상황) / rarely : 좀처럼 ~않다` },
      { en: `The problem is not that we are lazy but that we have come to believe every minute must be productive.`, ko: `문제는 우리가 게을러서가 아니라, 모든 순간이 생산적이어야 한다고 믿게 되었다는 점입니다.`, note: `not A but B : A가 아니라 B / come to believe : ~하게 되다 / must be productive : 생산적이어야 한다` },
      { en: `To make room for new ideas, then, we may need to protect moments in which we appear to be idle on purpose.`, ko: `그렇다면 새로운 생각이 들어올 자리를 만들기 위해, 우리는 겉보기에는 일부러 아무것도 안 하는 듯한 순간을 지켜 내야 할지 모릅니다.`, note: `To make room for : ~를 위한 자리를 만들기 위해(목적) / in which : 관계부사절 / appear to be : ~인 것처럼 보이다 / on purpose : 일부러` }
    ],
    why: [
      `'deadline을 쫓는' 것은 글에서 비판하는 '매 순간을 채우는' 모습과 같습니다.`,
      `정답 — 'doing nothing in particular', 'unoccupied'를 바꿔 말한 표현으로, 겉으로는 아무것도 안 하는 것처럼 보이지만 일부러 지켜 내는 시간이라는 뜻입니다.`,
      `'일정을 고수하는' 것은 오히려 글의 반대 방향입니다.`,
      `지문은 새로운 기술을 시험하는 시간이 아니라 아무것도 하지 않는 시간을 말합니다.`,
      `'모든 순간을 알차게 쓰는' 것은 필자가 문제로 지적한 태도입니다.`
    ],
    strategy: `빈칸 추론은 'Yet / instead / not A but B' 같은 반전·대조 신호어에 답이 있습니다. 이 글은 '빈틈을 채우는 현대'와 '아무것도 안 하는 시간의 가치'를 맞세운 뒤, 마지막에 'To make room for new ideas'라고 목적을 밝힙니다. 빈칸에는 앞의 'doing nothing in particular'를 바꿔 말한 ②가 들어와야 합니다.`
  },
  {
    id: 'e12',
    no: 12,
    type: '무관',
    typeName: '무관한 문장',
    topic: '10대 시절 노래가 오래 기억되는 까닭',
    difficulty: '표준',
    timeSec: 70,
    direction: '다음 글에서 전체 흐름과 관계없는 문장은?',
    passage: [
      [
        `Many adults can recall the lyrics of songs they heard in their early teens far more easily than tunes they listened to last month.`,
        `① This is partly because music heard during adolescence is tied to a flood of new emotions and first-time experiences.`,
        `② The brain tends to preserve memories that carry strong feeling, and the songs of those years arrive exactly when that machinery is at its most active.`,
        `③ The result is a kind of musical time capsule that stays vivid long after the events around it have faded.`,
        `④ By contrast, seniors who continue to practice an instrument retain better finger control than those who stop playing.`,
        `⑤ What sounds like a simple preference for old songs, then, is really a trace of how the adolescent brain saves what matters.`
      ]
    ],
    options: ['①', '②', '③', '④', '⑤'],
    answer: 3,
    evidence: `글은 '10대에 들은 노래가 오래 기억되는 이유'를 감정·뇌의 기억 작용으로 설명합니다. ④는 갑자기 '악기를 계속 연주하는 노년층의 손가락 조작'이라는 다른 화제로 넘어가므로 전체 흐름과 관계없습니다.`,
    explain: [
      { en: `Many adults can recall the lyrics of songs they heard in their early teens far more easily than tunes they listened to last month.`, ko: `많은 성인이 지난달에 들은 곡보다 10대 초에 들은 노래의 가사를 훨씬 쉽게 기억해 냅니다.`, note: `recall : 기억해 내다 / (that) they heard : 목적격 관계대명사 생략` },
      { en: `This is partly because music heard during adolescence is tied to a flood of new emotions and first-time experiences.`, ko: `이는 부분적으로 10대에 들은 음악이 쏟아지는 새로운 감정과 처음 겪는 경험과 연결되어 있기 때문입니다.`, note: `be tied to : ~와 묶여 있다 / a flood of : 쏟아지는` },
      { en: `The brain tends to preserve memories that carry strong feeling, and the songs of those years arrive exactly when that machinery is at its most active.`, ko: `뇌는 강한 감정을 담은 기억을 보존하는 경향이 있고, 그 시절의 노래는 바로 그 기억 장치가 가장 활발할 때 들어옵니다.`, note: `preserve : 보존하다 / machinery : (기억의) 작동 체계 / at its most active : 가장 활발할 때` },
      { en: `The result is a kind of musical time capsule that stays vivid long after the events around it have faded.`, ko: `그 결과는, 주변의 사건들이 흐려진 뒤에도 오래 선명하게 남는 일종의 음악적 타임캡슐입니다.`, note: `time capsule : 타임캡슐 / stay vivid : 선명하게 남다 / have faded : 현재완료` },
      { en: `By contrast, seniors who continue to practice an instrument retain better finger control than those who stop playing.`, ko: `반면에 악기를 계속 연습하는 노년층은 연주를 멈춘 사람들보다 손가락 조작 능력을 더 잘 유지합니다.`, note: `by contrast : 반면에 / retain : 유지하다 / those who : ~하는 사람들` },
      { en: `What sounds like a simple preference for old songs, then, is really a trace of how the adolescent brain saves what matters.`, ko: `그렇다면 옛 노래에 대한 단순한 선호처럼 들리는 것은 실은 10대의 뇌가 중요한 것을 저장하는 방식을 보여 주는 흔적입니다.`, note: `What sounds like : ~처럼 들리는 것(주어절) / a trace of how ... : ~의 흔적 / what matters : 중요한 것` }
    ],
    why: [
      `①은 첫 문장의 현상을 '감정·경험과의 연결'로 설명하므로 자연스럽게 이어집니다.`,
      `②는 ①의 '감정'을 '뇌의 기억 보존 작용'으로 구체화합니다.`,
      `③은 ①·②의 내용을 '음악적 타임캡슐'로 정리하며 ⑤로 이어지는 다리 역할을 합니다.`,
      `정답 — ④는 '악기 연주를 하는 노년층의 손가락 조작'이라는 전혀 다른 화제를 꺼내 앞뒤 맥락과 이어지지 않습니다.`,
      `⑤는 '옛 노래에 대한 선호'로 돌아와 ①~③의 내용을 마무리하므로 글의 결론으로 적절합니다.`
    ],
    strategy: `무관한 문장은 '앞 문장의 핵심어'가 다음 문장에서 이어지는지로 봅니다. ④는 갑자기 'seniors'와 'instrument 연주'로 화제가 바뀌어 앞의 '청소년기 음악 기억'과 연결되지 않습니다. ⑤는 다시 '옛 노래에 대한 선호'로 돌아오므로 ④가 끼어든 것이죠.`
  }
]);
