from pathlib import Path

p = Path("core/services/channel_sync.py")

text = p.read_text()

text = text.replace(
"""
            names[d.entity.id] = d.name
""",
"""
            names[d.entity.id] = d.name

            if d.entity.id > 0:
                names[-1000000000000 - d.entity.id] = d.name
"""
)

p.write_text(text)

print("sync id fixed")
