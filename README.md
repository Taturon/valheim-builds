# valheim-builds

Valheim の建築を、ブラウザで回して見られる3Dにしたもの。

https://taturon.github.io/valheim-builds/

| フォルダ | 中身 |
|---|---|
| `ashlands-outpost/` | 灰の地前哨拠点 |
| `flametal-refinery/` | 炎金精錬所 |

## 作り方

```
python tools/build.py <元の3D.html> <フォルダ名> <題名>
```

元の3D.htmlは読むだけで、書き換えない。画面を直すときは `tools/template.html` を直して作り直す。
建築を増やすときは、フォルダ名を英小文字とハイフンにして作り、トップの `index.html` と上の表に1行足す。

非公式のファン制作物です。Valheim は Iron Gate AB の作品です。
