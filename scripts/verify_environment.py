"""Environment and dependency verification utility.

Verifies that Python version, PyTorch, PyTorch Geometric, XGBoost, Polars,
and scientific dependencies are installed and functioning properly without errors.
"""

import sys


def check_env() -> bool:
    print("=" * 60)
    print("Full Spectrum Player Value (FSPV) — Environment Check")
    print("=" * 60)

    # 1. Python version
    py_ver = sys.version_info
    print(f"[*] Python Version: {py_ver.major}.{py_ver.minor}.{py_ver.micro}")
    if not (py_ver.major == 3 and 11 <= py_ver.minor <= 13):
        print(f"[!] Warning: Recommended Python version is >= 3.11, < 3.13 (found {py_ver.major}.{py_ver.minor})")
    else:
        print("  [PASS] Python version compatible")

    all_ok = True

    # 2. Scientific & Data packages
    packages = [
        ("polars", "Polars"),
        ("numpy", "NumPy"),
        ("scipy", "SciPy"),
        ("sklearn", "Scikit-Learn"),
        ("xgboost", "XGBoost"),
        ("shap", "SHAP"),
        ("matplotlib", "Matplotlib"),
    ]

    for mod, name in packages:
        try:
            m = __import__(mod)
            ver = getattr(m, "__version__", "installed")
            print(f"  [PASS] {name:<15} : {ver}")
        except ImportError as e:
            print(f"  [FAIL] {name:<15} : NOT FOUND ({e})")
            all_ok = False

    # 3. PyTorch
    try:
        import torch
        print(f"  [PASS] {'PyTorch':<15} : {torch.__version__}")
        device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"  [INFO] Default Device  : {device}")
        # Test basic tensor computation
        t = torch.randn(5, 5, device=device)
        _ = t @ t.T
        print("  [PASS] Tensor compute  : OK")
    except Exception as e:
        print(f"  [FAIL] PyTorch check failed: {e}")
        all_ok = False

    # 4. PyTorch Geometric
    try:
        import torch_geometric
        from torch_geometric.nn import SAGEConv

        print(f"  [PASS] {'PyTorch Geometric':<15} : {torch_geometric.__version__}")

        # Verify minimal GNN forward pass
        x = torch.randn(4, 4)
        edge_index = torch.tensor([[0, 1, 2, 3], [1, 2, 3, 0]], dtype=torch.long)
        conv = SAGEConv(4, 8)
        out = conv(x, edge_index)
        assert out.shape == (4, 8)
        print("  [PASS] GNN forward test: OK")
    except Exception as e:
        print(f"  [FAIL] PyTorch Geometric check failed: {e}")
        all_ok = False

    print("=" * 60)
    if all_ok:
        print("[+] SUCCESS: All required libraries are ready for FSPV execution!")
        return True
    else:
        print("[!] FAILURE: One or more components failed verification.")
        return False


if __name__ == "__main__":
    success = check_env()
    sys.exit(0 if success else 1)
