"""Small demo for the template package."""

from claude_coworker_template import normalise_text

if __name__ == "__main__":
    sample = "  Hello   from    Claude coworker template!  "
    print(normalise_text(sample))
