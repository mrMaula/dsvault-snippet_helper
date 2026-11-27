import ast
import json
import re
import sys
from pathlib import Path

ALLOWED_TYPES = {"snippet", "helper"}
ALLOWED_CATEGORIES = {"cleaning", "eda", "modeling", "evaluation", "viz", "io"}
ID_PATTERN = re.compile(r"^[a-z0-9-]+$")
CODE_BLOCK_PATTERN = re.compile(r"```([a-zA-Z0-9_-]*)\n(.*?)```", re.DOTALL)


def parse_frontmatter(raw_text: str, file_path: Path) -> tuple[dict, str]:
    text = raw_text.lstrip("\ufeff").replace("\r\n", "\n")
    if not text.startswith("---\n"):
        raise ValueError(f"{file_path}: missing opening YAML frontmatter '---'")

    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        raise ValueError(f"{file_path}: missing closing YAML frontmatter '---'")

    fm_block, body = parts
    fm_lines = fm_block.splitlines()[1:]
    meta: dict = {}
    current_list_key: str | None = None

    for line in fm_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        if re.match(r"^\s*-\s+", line) and current_list_key is not None:
            item_val = re.sub(r"^\s*-\s+", "", line).strip().strip('"').strip("'")
            meta[current_list_key].append(item_val)
            continue

        if ":" not in line:
            raise ValueError(f"{file_path}: invalid metadata line -> {line}")

        key, raw_val = line.split(":", 1)
        key = key.strip()
        val = raw_val.strip()
        current_list_key = None

        if val == "":
            meta[key] = []
            current_list_key = key
        elif val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            if not inner:
                meta[key] = []
            else:
                meta[key] = [
                    part.strip().strip('"').strip("'")
                    for part in inner.split(",")
                    if part.strip()
                ]
        else:
            meta[key] = val.strip('"').strip("'")

    return meta, body.strip()


def extract_code_and_notes(body: str, file_path: Path) -> tuple[str, str, str]:
    match = CODE_BLOCK_PATTERN.search(body)
    if not match:
        raise ValueError(f"{file_path}: missing fenced code block (```...```)")

    language = (match.group(1) or "text").strip().lower()
    code = match.group(2).rstrip("\n")
    if not code.strip():
        raise ValueError(f"{file_path}: code block is empty")

    outside = (body[: match.start()] + body[match.end() :]).strip()
    outside = re.sub(r"\n{3,}", "\n\n", outside)
    return language, code, outside


def validate_item(item: dict, seen_ids: set[str], file_path: Path) -> None:
    required = ["id", "title", "type", "category", "stack"]
    for field in required:
        val = item.get(field)
        if not val or (isinstance(val, list) and len(val) == 0):
            raise ValueError(f"{file_path}: missing or empty required field '{field}'")

    item_id = item["id"]
    if not isinstance(item_id, str) or not ID_PATTERN.match(item_id):
        raise ValueError(f"{file_path}: invalid 'id' format '{item_id}' (use [a-z0-9-])")

    if item_id in seen_ids:
        raise ValueError(f"{file_path}: duplicate 'id' '{item_id}'")
    seen_ids.add(item_id)

    item_type = item["type"]
    if item_type not in ALLOWED_TYPES:
        raise ValueError(f"{file_path}: invalid 'type' '{item_type}' (allowed: {sorted(ALLOWED_TYPES)})")

    category = item["category"]
    if category not in ALLOWED_CATEGORIES:
        raise ValueError(
            f"{file_path}: invalid 'category' '{category}' (allowed: {sorted(ALLOWED_CATEGORIES)})"
        )

    if not isinstance(item["stack"], list) or not all(isinstance(s, str) and s for s in item["stack"]):
        raise ValueError(f"{file_path}: 'stack' must be a non-empty list of strings")

    lang = item["language"]
    if lang in {"python", "py"}:
        try:
            ast.parse(item["code"])
        except SyntaxError as exc:
            raise ValueError(f"{file_path}: Python syntax error at line {exc.lineno}: {exc.msg}") from exc


def build_vault(vault_dir: Path, template_path: Path, output_path: Path) -> None:
    if not vault_dir.exists():
        raise FileNotFoundError(f"Vault directory not found: {vault_dir}")
    if not template_path.exists():
        raise FileNotFoundError(f"Template file not found: {template_path}")

    md_files = sorted(vault_dir.glob("*.md"))
    seen_ids: set[str] = set()
    items: list[dict] = []

    for md_file in md_files:
        raw = md_file.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(raw, md_file)
        language, code, body_desc = extract_code_and_notes(body, md_file)

        assumptions = meta.get("assumptions", [])
        if isinstance(assumptions, str):
            assumptions = [assumptions] if assumptions else []

        tags = meta.get("tags", [])
        if isinstance(tags, str):
            tags = [tags] if tags else []

        notes = meta.get("notes", "")
        if body_desc:
            notes = f"{notes}\n\n{body_desc}".strip() if notes else body_desc

        item = {
            "id": meta["id"],
            "title": meta["title"],
            "type": meta["type"],
            "category": meta["category"],
            "stack": [s.lower() for s in meta["stack"]],
            "tags": [t.lower() for t in tags],
            "assumptions": assumptions,
            "notes": notes,
            "language": language,
            "code": code,
            "source_file": md_file.name,
        }
        validate_item(item, seen_ids, md_file)
        items.append(item)

    payload = json.dumps(items, ensure_ascii=False, indent=2).replace("</script>", "<\\/script>")
    template_html = template_path.read_text(encoding="utf-8")
    placeholder = "/*__VAULT_DATA__*/"
    if placeholder not in template_html:
        raise ValueError(f"{template_path}: missing placeholder '{placeholder}'")

    rendered = template_html.replace(placeholder, payload, 1)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(rendered, encoding="utf-8")
    print(f"Built {output_path} ({len(items)} items)")


def main() -> int:
    root_dir = Path(__file__).resolve().parent.parent
    vault_dir = root_dir / "vault"
    template_path = root_dir / "generator" / "template.html"
    output_path = root_dir / "dist" / "index.html"

    try:
        build_vault(vault_dir, template_path, output_path)
    except Exception as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())