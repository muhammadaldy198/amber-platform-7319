#!/usr/bin/env python3
"""
Generate the funniest one-line late excuse.
Writes a single sentence under 200 characters to /output/entry.txt
"""
import os


OUTPUT_DIR = "/output"
EXCUSE = "My breakfast burrito structurally failed and I stayed to honor the fallen."


def main():
    """Generate and write the late excuse entry."""
    # Create output directory if it doesn't exist
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # Write the excuse to the output file
    output_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
