#!/usr/bin/env python3
import os

output_dir = "/output"
os.makedirs(output_dir, exist_ok=True)

# Grandma's TikTok debut - revised for maximum charm
entry = "Dear, I've joined TikTok. My dance to 'Savage' has 3 views — your grandpa, the cat, and a very confused Russian bot."

with open(os.path.join(output_dir, "entry.txt"), "w") as f:
    f.write(entry)
