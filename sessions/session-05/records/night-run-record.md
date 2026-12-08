# Night run - Ghost in the Workflow record

- **Purpose:** drafts board-update notes and competitor summaries overnight, so Carla starts the morning with findings, not a blank page.
- **Owner:** Carla Brennan.
- **How to use it:** runs on a schedule every weeknight. Each morning the owner reviews the findings and decides what to use.
- **Depends on:** the CRM (read-only), public competitor news, and the scheduled task in the approved AI tool.
- **Can reach:** reads the CRM. Writes findings to a drafts folder. Nothing changes overnight and nothing is sent.
- **Decisions and rejected approaches:** findings, not changes - the run never updates the CRM. Rejected: letting it update deal stages on its own.
- **Known limits:** competitor summaries can be a few days stale. Every finding needs the owner's read before it goes into a board update.
- **Review:** when the owner changes, the CRM changes, or the board-update format changes.
