"""只读列出当前 AI Agent 提供的技能目录，供提示词生成器按阶段选择。"""

import argparse
import json
import os
from pathlib import Path
import re
import sys


def codex_roots(project):
    """仅在宿主明确为 Codex 时补充其项目、用户和系统目录，其他 Agent 不继承这些路径。"""
    try:
        project = project.resolve(strict=True)
        if not project.is_dir():
            raise NotADirectoryError(project)
        for folder in (project, *project.parents):
            yield folder / ".agents" / "skills"
            yield folder / ".codex" / "skills"
            if (folder / ".git").exists():
                break
    except (OSError, RuntimeError) as exc:
        # 项目不可读时仍可使用用户技能，不能替换成其他工作区的专属技能。
        report(project, exc)

    home = Path.home()
    yield home / ".agents" / "skills"
    yield Path(os.environ.get("CODEX_HOME") or home / ".codex") / "skills"
    if os.name == "posix":
        yield Path("/etc/codex/skills")


def report(path, reason):
    """只报告异常来源和原因，不把不可读、格式异常的文件当成已确认的职能。"""
    print(f"{path}：{reason}", file=sys.stderr)


def manifests(roots):
    """按安装根查找技能包，跟随链接但按真实目录去重，遇到包入口后不再扫描包内示例。"""
    seen = set()
    pending = list(reversed(roots))
    while pending:
        folder = pending.pop()
        try:
            real = folder.resolve(strict=True)
            if real in seen:
                continue
            seen.add(real)
            manifest = folder / "SKILL.md"
            if manifest.is_file():
                yield manifest
                continue
            for child in sorted(folder.iterdir(), reverse=True):
                if child.name.startswith(".") and child.name != ".system":
                    continue
                # 卸载或停用后可能只剩示例和测试包，不能从这些资料推导可调用技能。
                if folder not in roots and child.name.lower() in {
                    "examples", "references", "assets", "scripts", "tests", "evals"
                }:
                    continue
                if child.is_dir():
                    pending.append(child)
                elif child.is_symlink() and not child.exists():
                    report(child, "链接失效，已跳过")
        except FileNotFoundError:
            # 默认搜索位置可以不存在，不能据此判定其他目录也没有安装。
            continue
        except (OSError, RuntimeError) as exc:
            report(folder, exc)


def field(header, key):
    """提取顶层单行或折行文本作匹配摘要，不把嵌套字段、注释或正文当成调用名。"""
    match = re.search(rf"^{key}:[ \t]*(.*(?:\n(?:[ \t]+.*|$))*)", header, re.M)
    if not match:
        return ""
    parts = match.group(1).splitlines()
    if parts and re.fullmatch(r"[>|][-+0-9]*\s*(?:#.*)?", parts[0]):
        parts.pop(0)
    value = " ".join(line.strip() for line in parts if line.strip())
    if value.startswith('"'):
        return json.JSONDecoder().raw_decode(value)[0]
    if value.startswith("'"):
        quoted = re.fullmatch(r"'((?:[^']|'')*)'(?:\s+#.*)?", value)
        if not quoted:
            raise ValueError("单引号字段需人工核对")
        return quoted.group(1).replace("''", "'")
    return re.split(r"\s+#", value, maxsplit=1)[0].strip()


def inspect_skill(path):
    """读取名称和职能，不运行候选技能。复杂或不完整的元数据交给调用方按路径复核。"""
    with path.open(encoding="utf-8-sig") as source:
        # 限定摘要读取范围，避免把大段正文或其他提示词传入推荐上下文。
        header = source.read(65536).split("\n")
    if header[0].strip() != "---" or "---" not in header[1:]:
        raise ValueError("未找到完整的元数据头")
    text = "\n".join(header[1:header.index("---", 1)])
    name, description = field(text, "name"), field(text, "description")
    if not re.fullmatch(r"[\w.:-]+", name) or not description:
        raise ValueError("名称或职能缺失、格式特殊，请复核原文")
    return {"name": name, "description": description, "path": str(path)}


def main():
    """只查宿主确认的安装根；管理器须单独指定，不能凭本机目录存在推断当前 Agent。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, action="append", default=[], help="当前 Agent 的技能安装根或技能包目录，可重复")
    parser.add_argument("--codex", action="store_true", help="仅在 Codex 中补充其默认安装位置")
    parser.add_argument("--project", type=Path, help="与 --codex 配合，默认当前目录")
    parser.add_argument("--include-manager", action="store_true", help="查找技能管理器中的本机备选")
    args = parser.parse_args()
    if args.project and not args.codex:
        parser.error("--project 仅适用于 --codex；其他 Agent 请用 --root 指定技能目录")
    roots = []
    for root in args.root:
        root = root.expanduser()
        if root.is_dir():
            roots.append(root.absolute())
        else:
            report(root, "指定目录不可用，已跳过")
    if args.codex:
        roots.extend(codex_roots(args.project or Path.cwd()))
    # 平台入口排在管理器之前，真实路径相同时保留宿主链接，避免把源目录误作调用入口。
    if args.include_manager:
        roots.append(Path.home() / ".skills-manager" / "skills")
    if not roots:
        parser.error("未确定安装位置，请使用 --root 指定当前 Agent 的技能目录，或直接采用宿主提供的技能清单")
    for path in manifests(roots):
        try:
            item = inspect_skill(path)
        except (OSError, ValueError) as exc:
            report(path, exc)
            continue
        if item["name"] != "prompt-create":
            print(json.dumps(item, ensure_ascii=False))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    main()
