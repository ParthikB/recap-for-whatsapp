# Privacy

Last updated: 30 December 2026

Recap for WhatsApp has no server, account, analytics or tracking. Its author never receives your chat, your recap or any usage data.

- **What it reads:** the chat export you give Claude for the recap, and a sample PDF or settings if you add them. It doesn't look at other chats, Claude's memory or your chat history.
- **Where it runs:** in the workspace where Claude is running, which is Anthropic's cloud or your own computer. Claude reads the chat to write the recap, so your Claude account's privacy settings and Anthropic's privacy policy apply to it.
- **What it sends:** nothing. The scripts make no network requests, and the browser that makes the PDF is kept offline. If Python's Playwright package or a browser is missing, Claude asks before downloading them.
- **What it keeps:** nothing between chats. Working files and the finished PDF stay in the workspace, or wherever you save them, until you or the workspace removes them.

A group chat holds other people's words. Tell the members before you make a recap, check personal news with them, and share it only with the group.

Questions or a privacy concern: open an issue at https://github.com/parthikb/recap-for-whatsapp/issues. Don't paste private chat text there.
