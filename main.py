import json

import numpy as np


def run(d):
    users = d["accounts"]
    perms = sorted(set().union(*users.values()))
    x = np.array([[float(p in grants) for p in perms] for grants in users.values()])
    rank = d["rank"]
    if not 0 < rank < min(x.shape):
        raise ValueError("Rank must be below both matrix dimensions")
    findings = []
    for i, user in enumerate(users):
        peers = np.delete(x, i, axis=0)
        _, s, v = np.linalg.svd(peers, full_matrices=False)
        basis = v[: min(rank, int((s > 1e-9).sum()))]
        expected = x[i] @ basis.T @ basis
        for j in np.flatnonzero(x[i]):
            gap = float(1 - np.clip(expected[j], 0, 1))
            if gap > 0.01:
                findings.append(
                    dict(
                        user=user,
                        grant=perms[j],
                        gap=gap,
                        peer_count=int(peers[:, j].sum()),
                    )
                )
    return {"review": sorted(findings, key=lambda f: -f["gap"])[: max(0, d["limit"])]}


if __name__ == "__main__":
    import argparse
    from pathlib import Path

    parser = argparse.ArgumentParser(
        description="Recommend access reviews by learning typical permission patterns from peers."
    )
    parser.add_argument("input", nargs="?", default="sample.json")

    args = parser.parse_args()
    payload = json.loads(Path(args.input).read_text(encoding="utf-8-sig"))
    print(json.dumps(run(payload), indent=2, ensure_ascii=False, allow_nan=False))
