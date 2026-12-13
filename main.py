import os

# The greeting works. The other lines are the agent asking itself twice.
# One calm line of output, and the doubt stays in the comments.
LINE = (
    "The config is just my anxiety in YAML: one line prints hello world, "
    "and the other 399 keep asking if we're absolutely sure."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
