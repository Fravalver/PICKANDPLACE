from __future__ import annotations

from valver_pnp.domain.models import CandidateGeometry


def cluster_by_size(candidates: list[CandidateGeometry], tolerance: float = 0.15) -> list[list[CandidateGeometry]]:
    clusters: list[list[CandidateGeometry]] = []
    for candidate in candidates:
        for cluster in clusters:
            reference = cluster[0]
            width_ok = abs(candidate.width - reference.width) <= max(reference.width, 1e-9) * tolerance
            height_ok = abs(candidate.height - reference.height) <= max(reference.height, 1e-9) * tolerance
            if width_ok and height_ok:
                cluster.append(candidate)
                break
        else:
            clusters.append([candidate])
    return clusters
