"""Verify or fetch pinned model assets for the optional offline experiments."""
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen

from corpus import CORPUS, digest, freeze

if __name__=="__main__":
    root=(CORPUS/"Derived").resolve()
    for asset in json.loads(Path(__file__).with_name("asset-lock.json").read_text("utf-8")):
        p=(root/asset["path"]).resolve()
        if not p.is_relative_to(root):
            raise ValueError("invalid model path")
        if p.exists():
            with p.open("rb") as f:
                h=hashlib.file_digest(f,"sha256").hexdigest()
        else:
            with urlopen(asset["source"],timeout=180) as response:
                if response.status!=200:
                    raise ValueError("asset download failed")
                data=response.read()
            h=digest(data)
            if h==asset["sha256"]:
                freeze(p,data)
        if h!=asset["sha256"]:
            raise ValueError("asset checksum mismatch: "+p.name)
        print("Verified",asset["path"])
