# Recap for WhatsApp

Give Claude an exported WhatsApp group chat and get a year-in-review PDF that the group can read on their phones. Every joke, quote and number comes from the chat itself.

![Six pages from the recap of an invented group called Kettle Club](docs/preview.png)

*These pages are from an invented group.*

## What you get

- A cover with every member drawn as a mascot invented from the group's name
- Messages per month, the year's top story, and what happened to your plans
- A map of who replies to whom, and the words that give each person away
- A full page per member, with a role, a soul animal, three stats and a real quote
- One playful roast and one real compliment for everyone
- Moments to frame, a "Who said it?" quiz, and a letter from the group chat

## How to use it

**Quickest way:** export your chat without media, attach it in Claude, and paste: "Follow the instructions in https://github.com/ParthikB/recap-for-whatsapp to make a recap PDF of my attached WhatsApp chat. Ask me which year first."

1. In WhatsApp, open the group, choose **Export chat**, then **Without media**.
2. Attach the .zip or .txt file in Claude and ask for a recap.
3. Pick the year when Claude asks. You can also name topics or people to leave out.

Try one of these, with your own export or with the invented chat in the samples folder:

- "Make a year recap PDF from this WhatsApp group chat."
- "Which of us sends the most messages after midnight, and who gets the most laughs? Turn it into a recap."
- "Make a 2025 recap of this chat in Hindi, and leave out anything about work."

## What it runs

The plugin has one skill, with instructions and two Python scripts:

- One script reads the export, counts messages, searches them and checks that each quote is word for word.
- The other draws the pages and saves them as a PDF, using Playwright and an offline Chrome or Chromium browser. If those are missing, Claude asks before installing them.

It has no server, connectors, hooks or background tasks, and it sends your chat nowhere. The [privacy note](PRIVACY.md) has the details.

## If something goes wrong

- **No messages recognised:** check that the file is the original WhatsApp export, not a copy pasted into another app.
- **Days and months are swapped:** tell Claude which comes first in your export.
- **System notices are being counted:** exports in languages other than English word these differently. Ask Claude to check them before it starts.
- **Photos and voice notes are missing:** an export without media holds only text, so the recap can't describe them.

For help or a security concern, open an [issue](https://github.com/parthikb/recap-for-whatsapp/issues). Please don't paste private chat text there.

## Licence

The code is under the MIT licence. The Shrikhand and Mukta fonts are under the SIL Open Font License, and their licence files are included beside them.

This is an independent project. It is not made, endorsed or sponsored by WhatsApp or Meta, and WhatsApp is their trademark.
