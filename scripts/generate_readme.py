#!/usr/bin/env python3
"""Generate README.md from algebra-dexes.json.

Usage:
    python scripts/generate_readme.py          # write README.md
    python scripts/generate_readme.py --check  # exit 1 if README.md is stale
"""
import json
import re
import sys
from collections import Counter, OrderedDict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "algebra-dexes.json"
README = ROOT / "README.md"

ADDRESS_LABELS = OrderedDict(
    [
        ("factory", "Factory"),
        ("poolDeployer", "Pool Deployer"),
        ("swapRouter", "Swap Router"),
        ("quoter", "Quoter"),
        ("quoterV2", "QuoterV2"),
    ]
)


def slug(*parts):
    text = "-".join(parts).lower()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def date(iso):
    return datetime.strptime(iso, "%Y-%m-%dT%H:%M:%SZ").strftime("%Y-%m-%d")


def anchor(d):
    return slug(d["name"], d["network"])


def ref(d):
    return f"[{d['name']} ({d['network']})](#{anchor(d)})"


def subgraph_provider(url):
    if "api.studio.thegraph.com" in url:
        return "The Graph Studio"
    if "thegraph.com" in url:
        return "The Graph"
    if "goldsky.com" in url:
        return "Goldsky"
    if "0xgraph.xyz" in url:
        return "0xGraph"
    return "Self-hosted"


def subgraph_cell(url):
    """Short subgraph label for the overview table."""
    if not url:
        return "—"
    name = subgraph_provider(url)
    if "<API_KEY>" in url:
        return f"{name} 🔑"
    return f"[{name}]({url})"


def render(dexes):
    out = []
    w = out.append

    networks = Counter(d["network"] for d in dexes)
    protocols = {d["name"].split(" ")[0].lower() for d in dexes}
    versions = Counter(d["algebraVersion"] for d in dexes)

    # ---------- header ----------
    w("# Algebra Integrations")
    w("")
    w(
        "Registry of DEXes built on [Algebra](https://algebra.finance) — core contract "
        "addresses, pool init code hashes, plugin modules and subgraph endpoints, "
        "in one machine-readable file."
    )
    w("")
    w(
        f"**{len(dexes)}** deployments · **{len(protocols)}** protocols · "
        f"**{len(networks)}** networks · **{len(versions)}** Algebra versions"
    )
    w("")
    w("> [!NOTE]")
    w(
        "> The source of truth is [`algebra-dexes.json`](./algebra-dexes.json). "
        "This README is generated from it by "
        "[`scripts/generate_readme.py`](./scripts/generate_readme.py) — edit the JSON, "
        "then regenerate."
    )
    w("")

    # ---------- contents ----------
    w("## Contents")
    w("")
    w("- [All deployments](#all-deployments)")
    w("- [Networks](#networks)")
    w("- [Init code hashes](#init-code-hashes)")
    w("- [Plugin modules](#plugin-modules)")
    w("- [Deployment details](#deployment-details)")
    w("- [Using the data](#using-the-data)")
    w("- [Contributing](#contributing)")
    w("")

    # ---------- overview ----------
    w("## All deployments")
    w("")
    w(
        "Sorted by deployment date. Click a DEX for its full address list. "
        "🔑 — subgraph requires a The Graph API key."
    )
    w("")
    w("| # | DEX | Network | Algebra | Deployed | Factory | Subgraph |")
    w("|--:|-----|---------|---------|----------|---------|----------|")
    for i, d in enumerate(dexes, 1):
        sg = subgraph_cell(d["subgraph"])
        w(
            f"| {i} | [{d['name']}](#{anchor(d)}) | {d['network']} | "
            f"{d['algebraVersion']} | {date(d['deployedAt'])} | "
            f"`{d['addresses']['factory']}` | {sg} |"
        )
    w("")

    # ---------- networks ----------
    w("## Networks")
    w("")
    w("| Network | Deployments | DEXes |")
    w("|---------|:-----------:|-------|")
    for net, count in sorted(networks.items(), key=lambda kv: (-kv[1], kv[0])):
        names = ", ".join(
            f"[{d['name']}](#{anchor(d)})" for d in dexes if d["network"] == net
        )
        w(f"| {net} | {count} | {names} |")
    w("")

    # ---------- init code hashes ----------
    w("## Init code hashes")
    w("")
    w(
        "The `POOL_INIT_CODE_HASH` used to compute pool addresses off-chain via CREATE2 "
        "(`poolDeployer` + `keccak256(token0, token1)` for standard pools; custom pool "
        "deployers add the deployer address to the salt in Integral). Deployments built "
        "from the same bytecode share a hash."
    )
    w("")
    by_hash = OrderedDict()
    for d in dexes:
        by_hash.setdefault(d["initCodeHash"], []).append(d)
    w("| Init code hash | Algebra | Used by |")
    w("|----------------|---------|---------|")
    for h, ds in by_hash.items():
        vers = ", ".join(sorted({d["algebraVersion"] for d in ds}))
        users = ", ".join(ref(d) for d in ds)
        w(f"| `{h}` | {vers} | {users} |")
    w("")

    # ---------- plugins ----------
    w("## Plugin modules")
    w("")
    w("Features / plugin modules enabled by default in each deployment.")
    w("")
    modules = Counter(m for d in dexes for m in d["defaultPluginModules"])
    w("| Module | Deployments | Used by |")
    w("|--------|:-----------:|---------|")
    for m, count in sorted(modules.items(), key=lambda kv: (-kv[1], kv[0])):
        with_m = [d for d in dexes if m in d["defaultPluginModules"]]
        without_m = [d for d in dexes if m not in d["defaultPluginModules"]]
        if not without_m:
            users = "_all_"
        elif len(without_m) < len(with_m) / 2:
            users = "_all except_ " + ", ".join(ref(d) for d in without_m)
        else:
            users = ", ".join(ref(d) for d in with_m)
        w(f"| {m} | {count} | {users} |")
    w("")

    # ---------- details ----------
    w("## Deployment details")
    w("")
    w("Grouped by network.")
    w("")
    for net in sorted(networks):
        w(f"### {net}")
        w("")
        for d in (x for x in dexes if x["network"] == net):
            w(f'<a id="{anchor(d)}"></a>')
            w("")
            w(f"#### {d['name']} · {net}")
            w("")
            w(
                f"Algebra **{d['algebraVersion']}** · deployed {date(d['deployedAt'])} · "
                f"plugins: {', '.join(d['defaultPluginModules'])}"
            )
            w("")
            w("| Contract | Address |")
            w("|----------|---------|")
            for key, label in ADDRESS_LABELS.items():
                addr = d["addresses"].get(key)
                w(f"| {label} | {'`' + addr + '`' if addr else '—'} |")
            w(f"| Init code hash | `{d['initCodeHash']}` |")
            if d["subgraph"]:
                sg = f"{subgraph_provider(d['subgraph'])}: `{d['subgraph']}`"
            else:
                sg = "—"
            w(f"| Subgraph | {sg} |")
            w("")
            custom = d["addresses"].get("customPoolDeployers")
            if custom:
                w("<details>")
                w(f"<summary>Custom pool deployers ({len(custom)})</summary>")
                w("")
                for a in custom:
                    w(f"- `{a}`")
                w("")
                w("</details>")
                w("")
        w("[↑ back to top](#algebra-integrations)")
        w("")

    # ---------- usage ----------
    w("## Using the data")
    w("")
    w("### Schema")
    w("")
    w("```jsonc")
    w("{")
    w('  "name": "QuickSwap V4",             // DEX name')
    w('  "network": "Base",                  // chain')
    w('  "algebraVersion": "Integral 1.2.1", // 1.0 | 1.9 | Integral x.y.z')
    w('  "initCodeHash": "0x…",              // pool init code hash for CREATE2')
    w('  "deployedAt": "2025-05-26T12:36:33Z",')
    w('  "addresses": {')
    w('    "poolDeployer": "0x…",')
    w('    "factory": "0x…",')
    w('    "swapRouter": "0x…",')
    w('    "quoter": "0x…",')
    w('    "quoterV2": "0x…" | null,')
    w('    "customPoolDeployers": ["0x…"] | null')
    w("  },")
    w('  "defaultPluginModules": ["Dynamic Fee", "TWAP Oracle", …],')
    w('  "subgraph": "https://…" | null      // <API_KEY> = your The Graph key')
    w("}")
    w("```")
    w("")
    w("### Examples")
    w("")
    w("Fetch the raw file:")
    w("")
    w("```bash")
    w(
        "curl -s https://raw.githubusercontent.com/<org>/algebra-integrations/main/algebra-dexes.json"
    )
    w("```")
    w("")
    w("All factories on one network with `jq`:")
    w("")
    w("```bash")
    w(
        "jq -r '.[] | select(.network == \"Base\") | \"\\(.name)\\t\\(.addresses.factory)\"' "
        "algebra-dexes.json"
    )
    w("```")
    w("")
    w("TypeScript:")
    w("")
    w("```ts")
    w('import dexes from "./algebra-dexes.json";')
    w("")
    w('const integral = dexes.filter((d) => d.algebraVersion.startsWith("Integral"));')
    w("```")
    w("")
    w("Python:")
    w("")
    w("```python")
    w("import json")
    w("")
    w('dexes = json.load(open("algebra-dexes.json"))')
    w('by_factory = {d["addresses"]["factory"].lower(): d for d in dexes}')
    w("```")
    w("")
    w(
        "> [!TIP]\n"
        "> Address casing is mixed (some checksummed, some lowercase). "
        "Normalise with `.toLowerCase()` / `getAddress()` before comparing."
    )
    w("")

    # ---------- contributing ----------
    w("## Contributing")
    w("")
    w("1. Add or edit an entry in `algebra-dexes.json` (keep the array sorted by `deployedAt`).")
    w("2. Regenerate the README:")
    w("")
    w("   ```bash")
    w("   python scripts/generate_readme.py")
    w("   ```")
    w("")
    w("3. Commit both files.")
    w("")
    return "\n".join(out)


def main():
    dexes = json.loads(DATA.read_text(encoding="utf-8"))
    content = render(dexes)
    if "--check" in sys.argv:
        current = README.read_text(encoding="utf-8") if README.exists() else ""
        if current != content:
            print("README.md is out of date; run: python scripts/generate_readme.py")
            sys.exit(1)
        print("README.md is up to date")
        return
    with open(README, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print(f"Wrote {README.relative_to(ROOT)} ({len(dexes)} deployments)")


if __name__ == "__main__":
    main()
