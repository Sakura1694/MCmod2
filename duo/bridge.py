"""Read-only task dispatcher and Git scope checker for two independent clouds."""
import argparse
import json
import re
import subprocess
import sys

ROLES = ("codex", "agy")
BASE = "origin/duo/cloud"

def git(*args):
    return subprocess.check_output(["git", *args], stderr=subprocess.PIPE).decode("utf-8")

def allowed(path, rules):
    return any(path == r or (r.endswith("/") and path.startswith(r)) for r in rules)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["brief", "check"])
    parser.add_argument("number")
    parser.add_argument("role", nargs="?", choices=ROLES)
    a = parser.parse_args()
    if not re.fullmatch("[0-9]{3,8}", a.number):
        parser.error("编号使用 3 至 8 位数字")
    if a.action == "brief" and not a.role:
        parser.error("需要选择 codex 或 agy")
    prefix = "duo/" + a.number + "/"
    base = git("rev-parse", "--verify", BASE + "^{commit}").strip()
    task = json.loads(git("show", base + ":duo/tasks/" + a.number + ".json"))
    print("基线", base, task["goal"], task["contract"], sep="\n")
    rules, handoff, seen = {}, {}, set()
    errors = []
    for role in ROLES:
        spec = task[role]
        handoff[role] = "duo/handoff/" + a.number + "/" + role + ".md"
        rules[role] = spec["scope"] + [handoff[role]]
        for path in rules[role]:
            if not path or path.startswith("/") or "\\" in path or any(
                s in ("", ".", "..", ".git") for s in path.removesuffix("/").split("/")
            ):
                raise ValueError("路径无效 " + path)
        if a.action == "brief" and a.role == role:
            print("分支",prefix + role,"→ duo/cloud")
            print(spec["task"],spec["accept"],"允许改动",*rules[role],sep="\n")
    for role, other in zip(ROLES, reversed(ROLES)):
        if any(allowed(path, rules[other]) for path in rules[role]):
            raise ValueError("任务范围重叠，需先重新分工")
    if a.action == "brief":
        return 0
    for role in ROLES:
        ref = "origin/" + prefix + role
        if not git("branch","-r","--list",ref).strip():
            errors.append("等待交付或未获取分支 " + ref)
            continue
        head = git("rev-parse","--verify",ref+"^{commit}").strip()
        print(role, head)
        if git("merge-base",base,head).strip() != base:
            errors.append("基线不一致 " + role)
        files = set(git("diff","--no-renames","--name-only","-z",base,head).split("\0"))-{""}
        for path in sorted(files):
            print(" ",repr(path))
            if path in seen or not allowed(path,rules[role]):
                errors.append("重复修改或越界 " + repr(path))
        seen.update(files)
        report = handoff[role]
        if report not in files or not git("ls-tree",head,"--",report).startswith("100644 blob ") or not git("show",head+":"+report).strip():
            errors.append("缺少有效交接文件 " + report)
    print("\n".join(errors) if errors else "范围检查通过，仍需交叉审查与集成测试")
    return int(bool(errors))

if __name__=="__main__":
    try:
        sys.exit(main())
    except (subprocess.CalledProcessError, OSError, KeyError, ValueError, TypeError) as exc:
        print("检查失败，请确认任务格式及 git fetch origin 的结果",exc,file=sys.stderr)
        sys.exit(2)
