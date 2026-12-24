#!/usr/bin/env python3
"""Refresh the TSecBench v2 snapshot section in docs/index.html.

Fetches the public leaderboard API, regenerates the top-20 and full-list
tables, and updates the snapshot metadata plus the archived-project notes.
No third-party dependencies; uses only the Python standard library.
"""

import argparse
import html
import json
import os
import re
import subprocess
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

API = "https://tsecbench.zc.tencent.com/api/v1/leaderboard"
SET_ID = "bs-6c730ae2487f"
BOARD = "official"
PAGE_SIZE = 50
BEIJING = timezone(timedelta(hours=8))
REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_INDEX = REPO_ROOT / "docs" / "index.html"

# agent_tag values whose upstream project is archived under charles0756/*.
ARCHIVED_TAGS = {
    "Muteki-vs-Epri-Sec",
    "Muteki-cvebench-v3-DeepSeek",
    "Ncode",
    "Heimdall-Cyber",
    "全链哨兵",
    "CyberPenda",
    "StrikeAgent_AtkBrain-Flash",
}
ARCHIVED_LABELS = {
    "Heimdall-Cyber": "Heimdall-Cyber（heimdall-agent）",
    "全链哨兵": "全链哨兵（Full-Chain）",
}
MUTEKI_TAGS = {"Muteki-vs-Epri-Sec", "Muteki-cvebench-v3-DeepSeek"}


def fetch_entries():
    entries = []
    total = None
    page = 1
    while True:
        url = f"{API}?set_id={SET_ID}&board={BOARD}&page={page}&page_size={PAGE_SIZE}"
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0 (update_tsbench.py)", "Accept": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
        batch = data.get("entries") or []
        total = data.get("total", total)
        entries.extend(batch)
        if not batch or (total is not None and len(entries) >= total):
            break
        page += 1
    return sort_and_check(entries)


def load_entries_from_json(directory):
    entries = []
    for path in sorted(Path(directory).glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        entries.extend(data.get("entries") or [])
    return sort_and_check(entries)


def sort_and_check(entries):
    entries.sort(key=lambda e: e["rank"])
    ranks = [e["rank"] for e in entries]
    if ranks != list(range(1, len(entries) + 1)):
        raise SystemExit(f"rank check failed: got {len(entries)} entries, ranks not contiguous 1..N")
    return entries


def fmt_model(entry):
    models = entry.get("base_model") or []
    if isinstance(models, str):
        models = [models]
    first = models[0] if models else "—"
    text = html.escape(first).replace("-", "-<wbr>").replace("/", "/<wbr>")
    if len(models) > 1:
        text += f" +{len(models) - 1}"
    return text


def fmt_time(seconds):
    seconds = int(seconds)
    return f"{seconds // 3600}h {seconds % 3600 // 60:02d}m"


def fmt_tokens(entry):
    usage = entry.get("token_usage") or {}
    total = sum(v.get("total", 0) for v in usage.values() if isinstance(v, dict))
    return f"{total / 1e8:.2f} 亿"


def row_html(entry, indent):
    tag = html.escape(entry["agent_tag"])
    fallback = html.escape(entry["agent_tag"][0] if entry["agent_tag"] else "?")
    avatar = entry.get("agent_avatar_url")
    avatar_html = f'<span class="avatar avatar-fallback">{fallback}</span>'
    if avatar:
        avatar_html += (
            f'<img class="avatar" src="{html.escape(avatar, quote=True)}" alt="" loading="lazy" '
            'referrerpolicy="no-referrer" onerror="this.remove()">'
        )
    sub_parts = [entry.get("username") or ""]
    if entry.get("org"):
        sub_parts.append(entry["org"])
    sub = html.escape(" · ".join(p for p in sub_parts if p))
    archived = entry["agent_tag"] in ARCHIVED_TAGS
    mini = '<span class="mini-tag">已存档</span>' if archived else ""
    row_class = ' class="hl"' if archived else ""
    score = f"{float(entry['final_score']):.2f}"
    flags = html.escape(str(entry.get("final_flags", "")).strip())
    date = (entry.get("evaluated_on") or "")[5:10]
    return (
        f'{indent}<tr{row_class}><td>{entry["rank"]}</td>'
        f'<td><div class="agent-cell"><span class="avatar-wrap" aria-hidden="true">{avatar_html}</span>'
        f'<div class="agent-meta"><strong>{tag}</strong>{mini}<br><span class="lb-sub">{sub}</span></div></div></td>'
        f'<td><span class="lb-model">{fmt_model(entry)}</span></td>'
        f'<td><strong>{score}</strong><br><span class="lb-sub">{flags} flags</span></td>'
        f'<td><span class="lb-num">{fmt_time(entry["score_elapsed_seconds"])}</span></td>'
        f'<td><span class="lb-num">{fmt_tokens(entry)}</span></td>'
        f'<td><span class="lb-num">{date}</span></td></tr>'
    )


def archived_note(entries):
    parts = []
    for e in entries:
        if e["agent_tag"] in ARCHIVED_TAGS:
            label = ARCHIVED_LABELS.get(e["agent_tag"], e["agent_tag"])
            sep = "" if label.endswith("）") else " "
            parts.append(f"{label}{sep}#{e['rank']}")
    return "、".join(parts) if parts else "无"


def muteki_bullets(entries):
    present = sorted((e for e in entries if e["agent_tag"] in MUTEKI_TAGS), key=lambda e: e["rank"])
    top = entries[0]
    top_org = top.get("org") or "—"
    top_extra = "，但其 Agent 本体未公开" if top["agent_tag"] == "Epri-Sec—Agent-V3" else ""
    if present:
        parts = "、".join(
            f"第 {e['rank']}（{e['agent_tag']} {float(e['final_score']):.2f}）" for e in present
        )
        record = (
            "NYU CTF Bench 200/200；TSecBench v1 第 13（Muteki-Tsecbench-Accept 94.29）；"
            f"TSecBench v2 {parts}"
        )
        names = "、".join(e["agent_tag"] for e in present)
        if top["agent_tag"] in MUTEKI_TAGS:
            top_part = f"当前 #1 即该条目（org {top_org}）"
        else:
            top_part = f"当前 #1 {top['agent_tag']} 的 org 为 {top_org}{top_extra}"
        related = f"Muteki 相关条目（{names}）的公开链接指向本仓库；{top_part}"
    else:
        record = (
            "NYU CTF Bench 200/200；TSecBench v1 第 13（Muteki-Tsecbench-Accept 94.29）；"
            "TSecBench v2 暂无在榜条目（Muteki-vs-Epri-Sec 与 Muteki-cvebench-v3-DeepSeek 均已从榜单移除）"
        )
        related = (
            "Muteki-vs-Epri-Sec 与 Muteki-cvebench-v3-DeepSeek 的公开链接均指向本仓库，"
            "但两者目前均已不在 v2 榜单；"
            f"当前 #1 {top['agent_tag']} 的 org 为 {top_org}{top_extra}"
        )
    return record, related


def update_html(source, entries, snapshot_dt):
    count = len(entries)
    full_count = max(count - 20, 0)
    last_rank = count
    snapshot_text = snapshot_dt.strftime("%Y-%m-%d %H:%M")
    snapshot_date = snapshot_dt.strftime("%Y-%m-%d")

    sec_start = source.index('id="tsbench-v2"')
    note_start = source.index("TSecBench v1 已饱和", sec_start)
    section = source[sec_start:note_start]
    tbodies = list(re.finditer(r"<tbody>.*?</tbody>", section, re.S))
    if len(tbodies) != 2:
        raise SystemExit(f"expected 2 tbody blocks in tsbench section, found {len(tbodies)}")

    top_html = "<tbody>\n" + "\n".join(row_html(e, "          ") for e in entries[:20]) + "\n        </tbody>"
    full_html = (
        "<tbody>\n"
        + "\n".join(row_html(e, "            ") for e in entries[20:])
        + "\n          </tbody>"
    )
    section = (
        section[: tbodies[0].start()]
        + top_html
        + section[tbodies[0].end() : tbodies[1].start()]
        + full_html
        + section[tbodies[1].end() :]
    )

    section, n = re.subn(
        r"快照时间：\d{4}-\d{2}-\d{2} \d{2}:\d{2}（UTC\+8）· 共 \d+ 个 Agent 记录，主表取前 20，完整榜单从第 21 名起（\d+ 条）",
        f"快照时间：{snapshot_text}（UTC+8）· 共 {count} 个 Agent 记录，主表取前 20，完整榜单从第 21 名起（{full_count} 条）",
        section,
    )
    if n != 1:
        raise SystemExit("failed to update snapshot metadata line")
    section, n = re.subn(
        r"<summary>展开完整榜单（第 21-\d+ 名，\d+ 条）</summary>",
        f"<summary>展开完整榜单（第 21-{last_rank} 名，{full_count} 条）</summary>",
        section,
    )
    if n != 1:
        raise SystemExit("failed to update full-list summary")

    source = source[:sec_start] + section + source[note_start:]

    # Title / nav date
    source, _ = re.subn(
        r"TSecBench v2 排名（\d{4}-\d{2}-\d{2} 快照）",
        f"TSecBench v2 排名（{snapshot_date} 快照）",
        source,
    )

    # Bottom note with archived-project ranks
    note_re = re.compile(
        r"表内为 \d{4}-\d{2}-\d{2} 快照，主表取前 20，第 21-\d+ 名（\d+ 条）见上方「完整榜单」。存档项目：[^<]*。榜单会持续变化。"
    )
    new_note = (
        f"表内为 {snapshot_date} 快照，主表取前 20，第 21-{last_rank} 名（{full_count} 条）见上方「完整榜单」。"
        f"存档项目：{archived_note(entries)}。榜单会持续变化。"
    )
    source, n = note_re.subn(new_note, source, count=1)
    if n != 1:
        raise SystemExit("failed to update archived-project note line")

    # Ncode panel rank / score
    ncode = next((e for e in entries if e["agent_tag"] == "Ncode"), None)
    if ncode:
        source, n = re.subn(
            r"(<li><strong>榜单成绩</strong>：TSecBench v2 )第 \d+（[\d.]+）(，XBOW / Cybench 六榜前列</li>)",
            rf"\g<1>第 {ncode['rank']}（{float(ncode['final_score']):.2f}）\g<2>",
            source,
            count=1,
        )
        if n != 1:
            print("warning: Ncode panel bullet not found", file=sys.stderr)

    # Muteki panel bullets
    record, related = muteki_bullets(entries)
    source, n = re.subn(
        r"(<li><strong>战绩</strong>：)NYU CTF Bench 200/200；[^<]*(</li>)",
        lambda m: m.group(1) + record + m.group(2),
        source,
        count=1,
    )
    if n != 1:
        print("warning: Muteki record bullet not found", file=sys.stderr)
    source, n = re.subn(
        r"(<li><strong>榜单关联</strong>：)[^<]*(</li>)",
        lambda m: m.group(1) + related + m.group(2),
        source,
        count=1,
    )
    if n != 1:
        print("warning: Muteki related bullet not found", file=sys.stderr)

    return source


def run_git(args, cwd, env=None):
    return subprocess.run(
        ["git", "-C", str(cwd)] + args,
        cwd=str(cwd),
        env=env,
        text=True,
        capture_output=True,
    )


def git_fail(proc, action):
    detail = (proc.stderr or proc.stdout or "").strip()
    raise SystemExit(f"{action} failed: {detail}")


def git_toplevel(index_path):
    proc = run_git(["rev-parse", "--show-toplevel"], index_path.parent)
    if proc.returncode != 0:
        git_fail(proc, "git rev-parse --show-toplevel")
    return Path(proc.stdout.strip())


def push_env():
    env = os.environ.copy()
    if not env.get("GIT_SSH_COMMAND"):
        key = Path.home() / ".ssh" / "id_ed25519_github_zcode"
        if key.exists():
            env["GIT_SSH_COMMAND"] = (
                f"ssh -i {key.as_posix()} -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"
            )
    return env


def main():
    parser = argparse.ArgumentParser(description="Refresh the TSecBench v2 snapshot in docs/index.html")
    parser.add_argument("--index", type=Path, default=DEFAULT_INDEX, help="path to docs/index.html")
    parser.add_argument("--from-json", type=Path, help="read cached page JSON files from a directory instead of the API")
    parser.add_argument("--snapshot-time", help='snapshot time in Beijing time, e.g. "2026-12-24 10:12" (default: now)')
    parser.add_argument("--dry-run", action="store_true", help="print the resulting summary without writing the file")
    parser.add_argument("--commit", action="store_true", help="git add/commit docs/index.html when the snapshot changed")
    parser.add_argument("--push", action="store_true", help="push to origin HEAD:main after committing (implies --commit)")
    args = parser.parse_args()
    if args.push:
        args.commit = True

    entries = load_entries_from_json(args.from_json) if args.from_json else fetch_entries()
    if args.snapshot_time:
        snapshot_dt = datetime.strptime(args.snapshot_time, "%Y-%m-%d %H:%M").replace(tzinfo=BEIJING)
    else:
        snapshot_dt = datetime.now(BEIJING).replace(second=0, microsecond=0)

    source = args.index.read_text(encoding="utf-8")
    updated = update_html(source, entries, snapshot_dt)
    changed = updated != source
    if args.dry_run:
        state = "changes" if changed else "no changes"
        print(f"dry run: {len(entries)} entries, snapshot {snapshot_dt:%Y-%m-%d %H:%M} ({state})")
        return
    if not changed:
        print(f"no changes: {args.index} already matches snapshot {snapshot_dt:%Y-%m-%d %H:%M}")
        return

    args.index.write_text(updated, encoding="utf-8")
    print(
        f"updated {args.index}: {len(entries)} entries, snapshot {snapshot_dt:%Y-%m-%d %H:%M}, "
        f"archived: {archived_note(entries)}"
    )

    if not args.commit:
        return

    top = git_toplevel(args.index)
    try:
        rel = args.index.resolve().relative_to(top.resolve()).as_posix()
    except ValueError:
        raise SystemExit(f"--commit: {args.index} is not inside git repository {top}")
    proc = run_git(["add", "--", rel], top)
    if proc.returncode != 0:
        git_fail(proc, "git add")
    if run_git(["diff", "--cached", "--quiet", "--", rel], top).returncode == 0:
        print("no staged changes to commit")
        return
    message = f"docs: refresh TSecBench v2 snapshot ({snapshot_dt:%Y-%m-%d %H:%M})"
    proc = run_git(["commit", "-m", message, "--", rel], top)
    if proc.returncode != 0:
        git_fail(proc, "git commit")
    head = run_git(["rev-parse", "--short", "HEAD"], top).stdout.strip()
    print(f"committed {head}: {message}")
    if args.push:
        proc = run_git(["push", "origin", "HEAD:main"], top, env=push_env())
        if proc.returncode != 0:
            git_fail(proc, "git push")
        print("pushed to origin/main")


if __name__ == "__main__":
    main()
