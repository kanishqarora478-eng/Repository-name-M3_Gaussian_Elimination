"""
Numerical verification for the 3x3 Gaussian Elimination project.

Verifies:
1. Original system A x = b and unique solution via NumPy.
2. Step-by-step elementary row operations and intermediate augmented matrices.
3. Determinant, rank, pivot elements, and Row Echelon Form (REF).
4. Back-substitution steps and residual error.
5. 3D plane equations and pairwise intersection lines passing through (1, 2, 3).
"""

import json
from pathlib import Path
import numpy as np


def verify_all() -> dict:
    # Original system:
    #   x +  y +  z = 6
    #  2x + 3y +  z = 11
    #   x + 2y + 3z = 14
    A = np.array([[1.0, 1.0, 1.0],
                  [2.0, 3.0, 1.0],
                  [1.0, 2.0, 3.0]], dtype=float)
    b = np.array([6.0, 11.0, 14.0], dtype=float)

    M0 = np.column_stack([A, b])

    # Step 1: Eliminate column 1 below pivot (1,1) = 1
    M1 = M0.copy()
    M1[1] = M1[1] - 2.0 * M1[0]  # R2 -> R2 - 2*R1
    M1[2] = M1[2] - 1.0 * M1[0]  # R3 -> R3 - R1

    expected_M1 = np.array([
        [1.0, 1.0,  1.0,  6.0],
        [0.0, 1.0, -1.0, -1.0],
        [0.0, 1.0,  2.0,  8.0],
    ])
    assert np.allclose(M1, expected_M1), f"M1 mismatch: {M1}"

    # Step 2: Eliminate column 2 below pivot (2,2) = 1
    M2 = M1.copy()
    M2[2] = M2[2] - 1.0 * M2[1]  # R3 -> R3 - R2

    expected_M2 = np.array([
        [1.0, 1.0,  1.0,  6.0],
        [0.0, 1.0, -1.0, -1.0],
        [0.0, 0.0,  3.0,  9.0],
    ])
    assert np.allclose(M2, expected_M2), f"M2 mismatch: {M2}"

    # Step 3: Back substitution from M2 (Row Echelon Form)
    z = M2[2, 3] / M2[2, 2]
    y = (M2[1, 3] - M2[1, 2] * z) / M2[1, 1]
    x = (M2[0, 3] - M2[0, 1] * y - M2[0, 2] * z) / M2[0, 0]

    sol_backsub = np.array([x, y, z])
    sol_numpy = np.linalg.solve(A, b)
    assert np.allclose(sol_backsub, np.array([1.0, 2.0, 3.0])), f"Unexpected solution: {sol_backsub}"
    assert np.allclose(sol_backsub, sol_numpy), f"Backsub vs np.linalg.solve mismatch"

    # Residual check on original equations
    residual = A @ sol_backsub - b
    assert np.allclose(residual, np.zeros(3)), f"Non-zero residual: {residual}"

    # Residual check on Row Echelon Form planes (equivalent system)
    A_ref = M2[:, :3]
    b_ref = M2[:, 3]
    residual_ref = A_ref @ sol_backsub - b_ref
    assert np.allclose(residual_ref, np.zeros(3)), f"Non-zero REF residual: {residual_ref}"

    det_A = float(np.linalg.det(A))
    rank_A = int(np.linalg.matrix_rank(A))
    rank_M0 = int(np.linalg.matrix_rank(M0))
    cond_A = float(np.linalg.cond(A))

    # Pairwise intersection directions for 3D planes (cross products of normals)
    n1, n2, n3 = A[0], A[1], A[2]
    d12 = np.cross(n1, n2)
    d23 = np.cross(n2, n3)
    d13 = np.cross(n1, n3)

    # Verify (1,2,3) + t*d12 lies on both Plane 1 and Plane 2
    for t in (-1.5, 0.0, 2.0):
        pt = sol_backsub + t * d12
        assert np.isclose(np.dot(n1, pt), b[0])
        assert np.isclose(np.dot(n2, pt), b[1])

    report = {
        "A": A.tolist(),
        "b": b.tolist(),
        "M0": M0.tolist(),
        "M1": M1.tolist(),
        "M2_REF": M2.tolist(),
        "pivots": [float(M2[0, 0]), float(M2[1, 1]), float(M2[2, 2])],
        "solution": {"x": float(x), "y": float(y), "z": float(z)},
        "numpy_solve": sol_numpy.tolist(),
        "residual_max_abs": float(np.max(np.abs(residual))),
        "residual_ref_max_abs": float(np.max(np.abs(residual_ref))),
        "determinant": round(det_A, 6),
        "rank_A": rank_A,
        "rank_augmented": rank_M0,
        "condition_number": round(cond_A, 6),
        "plane_normals": {"P1": n1.tolist(), "P2": n2.tolist(), "P3": n3.tolist()},
        "intersection_line_directions": {
            "P1_P2": d12.tolist(),
            "P2_P3": d23.tolist(),
            "P1_P3": d13.tolist(),
        },
        "all_checks_passed": True,
    }
    return report


if __name__ == "__main__":
    result = verify_all()
    print(json.dumps(result, indent=2))
    out_path = Path(__file__).resolve().parent.parent / "Assets" / "verification_report.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2))
    print(f"Saved verification report to {out_path}")
