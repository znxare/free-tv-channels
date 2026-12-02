#!/usr/bin/env python3
"""Regenerate docs/CHANNELS.md from channels.json.

    python scripts/make_channel_list.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICONS = {
    "Government": "🏛️", "Hindi news": "🗞️", "English news": "📰", "Business": "📈",
    "World news": "🌍", "Devotional": "🪔", "Music": "🎵", "Movies": "🎬",
    "Entertainment": "🎭", "Knowledge": "🦁", "Kids": "🧸",
}


def anchor(group):
    return group.lower().replace(" ", "-")


def main():
    with open(os.path.join(ROOT, "channels.json"), encoding="utf-8") as f:
        channels = json.load(f)

    groups = []  # keep the order the groups appear in
    for c in channels:
        if not groups or groups[-1][0] != c["group"]:
            groups.append((c["group"], []))
        groups[-1][1].append(c)

    out = ["# 📺 Channel list", "",
           f"> **{len(channels)} free live channels**, all from official, free-to-air broadcaster streams. "
           "This page is generated from [`channels.json`](../channels.json), the same file the app reads.", "",
           "| Group | Channels | Numbers |", "|---|---:|---|"]
    for g, cs in groups:
        out.append(f"| {ICONS.get(g, '📺')} [{g}](#{anchor(g)}) | {len(cs)} | {cs[0]['n']}–{cs[-1]['n']} |")
    for g, cs in groups:
        out += ["", f"## {g}", "", "| No. | Channel |", "|---:|---|"]
        out += [f"| {c['n']} | {c['name']} |" for c in cs]
    out += ["", "---", "",
            "Spotted a channel that stopped working, or know an official free stream we should add? "
            "[Open an issue](../../../issues/new/choose)."]

    with open(os.path.join(ROOT, "docs", "CHANNELS.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print(f"docs/CHANNELS.md: {len(channels)} channels in {len(groups)} groups")


if __name__ == "__main__":
    main()
