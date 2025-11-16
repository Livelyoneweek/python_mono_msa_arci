# scripts/gen_proto.py
from __future__ import annotations

import subprocess
from pathlib import Path
import sys


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]

    proto_root = repo_root / "common" / "proto" / "project-proto" / "src"
    proto_file = proto_root / "project_proto" / "prompt.proto"
    out_dir = proto_root / "project_proto" / "gen"

    out_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        sys.executable,
        "-m",
        "grpc_tools.protoc",
        f"-I{proto_root}",
        f"--python_out={out_dir}",
        f"--grpc_python_out={out_dir}",
        str(proto_file),
    ]

    print("[gen_proto] Running:", " ".join(map(str, cmd)))
    subprocess.check_call(cmd)
    print("[gen_proto] Done.")


if __name__ == "__main__":
    main()
