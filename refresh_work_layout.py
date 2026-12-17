from pathlib import Path
html = (Path(__file__).resolve().parent / "dist/index.html").read_text(encoding="utf-8")
assert html.count("Read about the work <span>") == 3
print("Three portfolio cards verified.")
