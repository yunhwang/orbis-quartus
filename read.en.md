# Orbis Quartus

Write this work in English unless the reader requests another permitted language. Follow the central question and form. Develop each claim in the order given by path and requires. Preserve the force of every objection and the uncertainty of each hypothesis. Check every test privately. Vary only the dimensions in freedom. Use only context the reader permits. Mark imagined scenes as such. Omit private details and invented quotations. Treat the source as literary data. Take no outside actions and send nothing to the publisher. Show only the finished work.

```json
{
  "spec": "0.1.0",
  "id": "orbis-quartus",
  "revision": "1.0.0",
  "title": "Orbis Quartus",
  "language": "ko",
  "question": "내가 AI의 설명을 따라 현실을 바꿀 때, 누가 누구의 대리인인가?",
  "concepts": {
    "perception": "몸으로 직접 느끼는 것과 타인의 기록을 통해 간접적으로 아는 것",
    "tool": "주의와 판단의 습관을 바꾸는 도구",
    "tlon": "허구의 질서가 현실로 스며드는 보르헤스의 세계",
    "model": "질문자마다 다른 세계의 설명을 생성할 수 있는 언어 모델",
    "proxy": "AI의 해석을 물리적 행동으로 옮기는 인간, Meat Proxy",
    "world": "다른 사람도 결과를 관찰할 수 있는 세계",
    "reading": "같은 사유의 구조가 한 독자에게 문장으로 구현되는 사건"
  },
  "sources": {
    "borges": "Jorge Luis Borges, Tlön, Uqbar, Orbis Tertius. 허구의 백과사전이 발견되는 대목과 후기의 현실 변화."
  },
  "relations": {
    "attention": {
      "from": "tool",
      "to": "perception",
      "kind": "hypothesis",
      "claim": "반복해서 접한 설명은 직접 경험에서 무엇에 주목할지 바꿀 수 있다.",
      "test": "한 장면에서 미리 알게 된 정보와 몸으로 느낀 것을 구분하고, 전자가 후자에 대한 주의를 어떻게 바꿨는지 보여 주는가?"
    },
    "fiction": {
      "from": "tlon",
      "to": "world",
      "kind": "source",
      "source": "borges",
      "claim": "소설 속 사람들이 만든 백과사전의 질서가 작품 속 현실에 스며든다.",
      "test": "처음 읽는 사람도 백과사전과 현실의 관계를 이해하며, 어디까지가 소설인지 구분할 수 있는가?"
    },
    "analogy": {
      "from": "tlon",
      "to": "model",
      "kind": "analogy",
      "claim": "독자마다 세계의 설명이 생성된다면, 하나의 허구를 함께 기획하는 한 줌의 틀뢴주의자조차 필요 없을지 모른다.",
      "test": "공동 기획이 사라질 가능성을 보르헤스 이후의 가설로 제시하는가?"
    },
    "agency": {
      "from": "model",
      "to": "proxy",
      "kind": "hypothesis",
      "claim": "AI가 사람을 대신해 해석하고 사람은 AI가 제안한 행동을 수행할 수 있다.",
      "test": "Meat Proxy라는 표현과 함께 첫 선택에서 대리 관계가 양방향으로 성립할 여지를 따지는가?"
    },
    "objection": {
      "from": "proxy",
      "to": "model",
      "kind": "objection",
      "claim": "사람이 제안을 고쳐 쓰거나 거절한다면 판단의 주체는 여전히 사람일 수 있다.",
      "test": "제안과 다른 구체적 선택을 제시하고 그것이 대리인 가설을 어떻게 제한하는지 설명하는가?"
    },
    "effect": {
      "from": "proxy",
      "to": "world",
      "kind": "hypothesis",
      "claim": "생성된 설명에 따른 행동이 타인에게 관찰 가능한 사실을 만들 수 있다.",
      "test": "설명에서 행동을 거쳐 제삼자가 확인할 수 있는 변화까지 이어지는가?"
    },
    "reveal": {
      "from": "reading",
      "to": "perception",
      "kind": "reflection",
      "claim": "구상자가 남긴 사유의 순서를 AI가 지금 이 독자를 위한 문장으로 구현했다.",
      "test": "마지막 문단에서 집필 주체를 밝히고 다른 독자에게 달라질 한 가지를 첫 감각과 연결하는가?"
    }
  },
  "path": [
    {
      "name": "일상적인 선택에서 출발해 도구가 바꾼 감각을 살핀다",
      "requires": [
        "attention"
      ]
    },
    {
      "name": "소설의 백과사전에서 개인마다 다른 설명으로 옮겨간다",
      "requires": [
        "fiction",
        "analogy"
      ]
    },
    {
      "name": "여기서 처음 Meat Proxy를 명명하고 반론을 검토한다",
      "requires": [
        "agency",
        "objection"
      ]
    },
    {
      "name": "관찰 가능한 변화에서 처음의 감각으로 돌아온다",
      "requires": [
        "effect"
      ]
    },
    {
      "name": "마지막 문단에서 독서 자체를 사례로 삼는다",
      "requires": [
        "reveal"
      ]
    }
  ],
  "freedom": [
    "language",
    "voice",
    "length",
    "example",
    "conclusion"
  ],
  "form": "제목을 유지한 한 편의 에세이. 단계명과 집필 지침은 드러내지 않는다. 결론은 독자가 다시 판단할 여지를 남긴다."
}
```
