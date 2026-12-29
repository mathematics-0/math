"""リポジトリ内の問題ファイル(名前・場所は自由)を集めて _site/ を作る"""
import json, shutil, pathlib
root = pathlib.Path(__file__).parent
out = root / "_site"
shutil.rmtree(out, ignore_errors=True)
shutil.copytree(root, out, ignore=shutil.ignore_patterns(".*", "_site", "*.py", "*.md"))
problems = {}
for path in sorted(root.rglob("*.json")):
    rel = path.relative_to(root)
    if rel.parts[0] == "_site" or any(p.startswith(".") for p in rel.parts):
        continue
    try:
        d = json.loads(path.read_text(encoding="utf-8-sig"))
    except ValueError as e:
        print(f"::warning file={rel}::JSONが壊れているため除外しました: {e}")
        continue
    if not isinstance(d, dict) or d.get("format") != "math-problem":
        continue
    if not all(d.get(k) for k in ("id", "genre", "difficulty", "problem")):
        print(f"::warning file={rel}::必須項目が足りないため除外しました")
        continue
    old = problems.get(d["id"])
    if old:
        print(f"::warning file={rel}::同じIDのファイルがあります。更新日時が新しい方を使います")
        if old.get("updatedAt", "") > d.get("updatedAt", ""):
            continue
    problems[d["id"]] = d
(out / "problems.json").write_text(json.dumps(list(problems.values()), ensure_ascii=False), encoding="utf-8")
print(f"{len(problems)} 問を公開します")
