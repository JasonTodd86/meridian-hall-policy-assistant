"""Builds the assistant's full instructions from the policy manifest.

Only policies marked "current" in policies/manifest.json are loaded.
To update a policy: drop in the new file, mark it current, mark the old one
superseded, and re-run this script (or just redeploy the Streamlit app,
which calls build_prompt() at startup). No code changes needed.
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent


def load_manifest():
    return json.loads((ROOT / "policies" / "manifest.json").read_text())["policies"]


def build_prompt():
    template = (ROOT / "prompt" / "system_prompt.md").read_text()
    blocks = []
    for p in load_manifest():
        if p["status"] != "current":
            continue  # superseded versions are never shown to the model
        text = (ROOT / "policies" / p["file"]).read_text().strip()
        blocks.append(
            f"===== BEGIN {p['title']} v{p['version']} (current, effective {p['effective']}) =====\n"
            f"{text}\n===== END {p['title']} v{p['version']} ====="
        )
    return template.replace("{{POLICIES}}", "\n\n".join(blocks))


def build_web():
    manifest = load_manifest()
    data = {
        "prompt": build_prompt(),
        "manifest": manifest,
        "texts": {p["file"]: (ROOT / "policies" / p["file"]).read_text() for p in manifest},
        "tests": json.loads((ROOT / "tests" / "test_cases.json").read_text()),
    }
    blob = json.dumps(data).replace("<", "\\u003c")
    html = (ROOT / "web" / "template.html").read_text().replace("__DATA__", blob)
    (ROOT / "web" / "index.html").write_text(html)
    print(f"web/index.html written ({len(html):,} bytes)")


if __name__ == "__main__":
    build_web()
