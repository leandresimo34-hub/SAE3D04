import os
import re
import discord

TOKEN = "LE_TOKEN_DE_VOTRE_BOT"
CHANNEL_ID = L_ID_DE_VOTRE_CHANNEL

OUTPUT_MD = "images.md"
IMG_DIR = "images"
IMG_EXTS = (".png", ".jpg", ".jpeg", ".gif", ".webp")

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)


@client.event
async def on_ready():
    os.makedirs(IMG_DIR, exist_ok=True)
    channel = client.get_channel(CHANNEL_ID) or await client.fetch_channel(CHANNEL_ID)

    lines = [f"# Export du salon #{channel.name}\n\n"]
    count = 0

    async for msg in channel.history(limit=None, oldest_first=True):
        date_str = msg.created_at.astimezone().strftime("%d/%m/%Y à %H:%M")
        author = msg.author.display_name
        lines.append(f"### {author} — {date_str}\n\n")

        if msg.content:
            lines.append(f"{msg.content}\n\n")

        for idx, att in enumerate(msg.attachments):
            safe_name = re.sub(r"[^a-zA-Z0-9._-]", "_", att.filename)
            filename = f"{msg.id}_{idx}_{safe_name}"
            filepath = os.path.join(IMG_DIR, filename)
            await att.save(filepath)

            rel_path = f"{IMG_DIR}/{filename}"
            is_img = (att.content_type and att.content_type.startswith("image/")) or filename.lower().endswith(IMG_EXTS)
            if is_img:
                lines.append(f"![{att.filename}]({rel_path})\n\n")
            else:
                lines.append(f"[{att.filename}]({rel_path})\n\n")

        lines.append("---\n\n")
        count += 1

    with open(OUTPUT_MD, "w", encoding="utf-8") as f:
        f.writelines(lines)

    print(f"Terminé : {count} messages exportés dans {OUTPUT_MD} (+ dossier {IMG_DIR}/).")
    await client.close()


client.run(TOKEN)