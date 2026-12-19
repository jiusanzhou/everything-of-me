#!/usr/bin/env python3
"""把 Agent 记忆同步回仓库，同步前扫描敏感标记，命中跳过。

用法: python3 scripts/sync.py <agent记忆源目录> <仓库🤖agents目录>
"""
import os, re, shutil, sys

# 敏感模式：按自己的环境自行扩展（如公司内网域名前缀）
SENSITIVE = re.compile(r"(corp\.|intranet\.|Bearer\s|auth_token|password\s*[:=]|api_key\s*[:=]|secret\s*[:=])", re.I)

def main(src, dst):
    synced, skipped = [], []
    for dirpath, _, files in os.walk(src):
        for f in files:
            if not f.endswith(".md"):
                continue
            p = os.path.join(dirpath, f)
            text = open(p, encoding="utf-8", errors="ignore").read()
            rel = os.path.relpath(p, src)
            if SENSITIVE.search(text):
                skipped.append(rel); continue
            target = os.path.join(dst, rel)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            if not os.path.exists(target) or open(target, encoding="utf-8").read() != text:
                shutil.copyfile(p, target); synced.append(rel)
    print(f"synced: {synced}")
    print(f"skipped (sensitive): {skipped}")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
