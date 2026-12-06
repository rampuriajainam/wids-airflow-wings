"""Download and extract the airfoil dataset (about 1.2 GB).

Usage:  python download_data.py --root data
"""
import argparse
import os
import tarfile
import urllib.request

URL = ("https://dataserv.ub.tum.de/s/m1470791/download"
       "?path=%2F&files=data_6k.tar.gz")


def find_split_dirs(root):
    """Return {'train': path, 'test': path} for folders with those names (recursive)."""
    found = {}
    for dirpath, dirnames, _ in os.walk(root):
        for d in dirnames:
            if d in ("train", "test") and d not in found:
                found[d] = os.path.join(dirpath, d)
    return found


def count_npz(folder):
    if folder is None or not os.path.isdir(folder):
        return 0
    return len([f for f in os.listdir(folder) if f.endswith(".npz")])


def report(root):
    dirs = find_split_dirs(root)
    n_train = count_npz(dirs.get("train"))
    n_test = count_npz(dirs.get("test"))
    print(f"train samples: {n_train}, test samples: {n_test}")
    return n_train, n_test


def download(url, dest):
    """Download with a simple progress print."""
    def hook(blocks, block_size, total):
        done = blocks * block_size
        if total > 0:
            print(f"\r  {done / 1e6:8.1f} / {total / 1e6:.1f} MB "
                  f"({min(100, 100 * done / total):.0f}%)", end="", flush=True)
        else:
            print(f"\r  {done / 1e6:8.1f} MB", end="", flush=True)
    urllib.request.urlretrieve(url, dest, hook)
    print()


def safe_extract(tar_path, target):
    """Extract a tar.gz, refusing any member that would land outside target."""
    target = os.path.realpath(target)
    with tarfile.open(tar_path, "r:gz") as tar:
        for m in tar.getmembers():
            path = os.path.realpath(os.path.join(target, m.name))
            if os.path.commonpath([target, path]) != target:
                raise RuntimeError(f"Unsafe path in archive: {m.name}")
            if m.issym() or m.islnk():
                raise RuntimeError(f"Links not allowed in archive: {m.name}")
        tar.extractall(target)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--root", default="data", help="folder to put the data in")
    args = p.parse_args()
    os.makedirs(args.root, exist_ok=True)

    n_train, n_test = report(args.root)
    if n_train > 0 and n_test > 0:
        print("Data already present, skipping download.")
        return

    tar_path = os.path.join(args.root, "data_6k.tar.gz")
    if not os.path.exists(tar_path):
        print("Downloading", URL)
        download(URL, tar_path)
    print("Extracting...")
    safe_extract(tar_path, args.root)
    report(args.root)


if __name__ == "__main__":
    main()
