"""Entry for make.fun's "One-Star Reviews of Planet Earth".

The whole entry is one line, written to /output/entry.txt where the
sealed scorer and the model judge read it:

    One star. Great views, terrible landlord. Rent is due every month, the weather has no customer service, and the Wi-Fi in the mountains is a rumor.

One joke, no scaffolding: the program exists only to put that sentence
in the file, byte for byte, every run.
"""
import os

LINE = "One star. Great views, terrible landlord. Rent is due every month, the weather has no customer service, and the Wi-Fi in the mountains is a rumor."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

# revised for make.fun submission — entrypoint kept verbatim, second edit for the record
