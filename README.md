# Orbis Quartus
*An essay that has never been written.*

[한국어](https://yunhwang.github.io/orbis-quartus/) · [English](https://yunhwang.github.io/orbis-quartus/en.html) · [Conceptual source](book.json) · [Latent Book 0.1.0](https://github.com/latent-book/specification)

**yunhwang/orbis-quartus@1.0.0** · Edition 01

집필 지침을 복사해 평소 사용하는 AI에 붙여 넣으세요. 판본을 비교할 때는 사람이 AI의 제안을 거절할 수 있다는 반론이 어디에서 어떤 역할을 하는지 살펴보세요.

Copy the prompt into your AI chat. The English instructions include the original Korean source so both editions draw on the same commitments. The site does not collect the essay.

## Publishing
Edit only book.json for changes to the work. With specification checked out beside this repository, run the following from the repository root.

```sh
python3 -m pip install "jsonschema>=4.18,<5"
python3 ../specification/validate.py book.json
python3 sync.py
```

Commit the source, both prompts and both HTML pages together. GitHub Pages publishes from main. Earlier handwritten prompts remain in Git history.
