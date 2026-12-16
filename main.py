# grader entrypoint
import os

LINE = "Production went down at 3 AM, and the status page confirms we are actively rolling back the mystery midnight push."


def main():
    # determine output directory
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # build content with single newline
    content = LINE + "\n"

    # validate constraints
    if not (1 <= len(content) <= 140 and content.strip() and content.count(chr(10)) == 1):
        raise ValueError("content validation failed")

    # write to primary output
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    # best-effort secondary write to /output if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    # print path and character count
    print(path)
    print(len(content))


if __name__ == "__main__":
    main()
