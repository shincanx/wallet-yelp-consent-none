import os

TEXT = (
    "★★☆☆☆ He apologizes to the barista for a $7 latte, then opens me at "
    "1 a.m. for a $212 concert ticket like I volunteered. "
    "Service: attentive. Consent: none. Still, he takes me everywhere."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
