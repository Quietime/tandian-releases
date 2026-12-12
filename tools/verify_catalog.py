"""Validate both offline catalogs against their shared release manifest."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(test, detail):
    if not test:
        raise ValueError(detail)


def verify(root):
    manifest = json.loads((root / "catalog-manifest.json").read_bytes())
    stable = json.loads((root / "version.json").read_bytes())
    require(manifest["schemaVersion"] == 1 and manifest["catalogVersion"] > 0, "Unknown schema or catalog version")
    require(0 < manifest["minAppVersionCode"] <= stable["versionCode"], "No compatible stable release")
    for channel in ("version.json", "qa-version.json"):
        info = json.loads((root / channel).read_bytes())
        url = "https://github.com/Quietime/tandian-releases/releases/download/v" + info["versionName"] + "/"
        require(info["versionCode"] > 0 and info["apkUrl"].startswith(url) and info["apkUrl"].endswith(".apk"), f"Check {channel}")
    for kind, filename, key in (("food", "food-catalog.json", "placeId"), ("activities", "activity-catalog.json", "activityId")):
        row = manifest[kind]
        require(row["url"].lower() == f"https://raw.githubusercontent.com/quietime/tandian-releases/main/{filename}", f"{kind}: URL")
        raw = (root / filename).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == row["sha256"], f"{kind}: checksum")
        records = json.loads(raw)
        require(isinstance(records, list) and len(records) == row["count"] > 0, f"{kind}: count")
        seen = set()
        for index, item in enumerate(records):
            identity = item.get(key)
            require(isinstance(identity, str) and identity.strip() and identity not in seen, f"{kind}[{index}]: invalid {key}")
            require(isinstance(item.get("name"), str) and item["name"].strip(), f"{kind}[{index}]: name")
            seen.add(identity)
        print(f"OK  {kind}  {len(seen)} records")


if __name__ == "__main__":
    verify(ROOT)
