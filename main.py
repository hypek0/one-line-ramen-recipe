"""Write the ramen recipe entry to /output/entry.txt."""
from pathlib import Path


def main():
    fragments = [
        "Simmer 1L dashi 20 min with ginger and garlic, ",
        "whisk in 2 tbsp miso and 1 tsp sesame oil; ",
        "boil 90g noodles 2:30, top egg, spring onion, ",
        "chilli oil, torched corn.",
    ]
    text = "".join(fragments)
    output_path = Path("/output")
    output_path.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(text) <= 200, len(text)
    (output_path / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
