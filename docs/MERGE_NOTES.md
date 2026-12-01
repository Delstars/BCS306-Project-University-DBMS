# Integration notes — November 29, 2026

The official database remains **UniversityProject1DB**. The unused schema and original archive have been removed from the current repository to avoid installation confusion.

| Contribution | Integration decision |
|---|---|
| NEXUS login, dashboard, sidebar, navy/blue palette | Adapted to the procedural Tkinter application; no class, ttk or incompatible SQL names |
| Report results | Aligned text table with horizontal and vertical scrollbars, preserving every result column |
| Student operations | All original fields/actions retained; load existing student for editing; callback ordering fixed |
| Registration and results | Original procedure calls and role privileges retained; successful operations refresh their displays |
| Section meetings | Original create operations retained; new meeting-list action |
| Draw.io and Mermaid ERD | Rebuilt editable diagrams with official field names, complete audit snapshots and relationship keys |
| Word schema and report drafts | Reviewed; useful organization and testing-evidence guidance retained in the maintained technical draft. The maintained technical documentation describes the official implementation. |
| Alternative SQL, role names, cached bytecode and redundant launch configs | Not imported into official implementation |

## Verification and testing

The official SQL files are unchanged. Start with an already configured official local database or run the setup on a disposable database only; the setup drops the named project database. The three role accounts are unchanged.

Run `python -m py_compile app/main.py app/test_connection.py`, then `python app/main.py`. Use the registrar, officer and report accounts separately. With a fresh baseline, the dashboard should show 6 sections, 1 active enrollment, 47 available seats (48 maximum seats less one active), and 8 registrations. Check Student Maintenance, phone management, registration/status updates, section/meeting creation, mark entry and completion, audit history, report results and permissions. Run the existing SQL test checklist and capture real outputs.

Static review is not a substitute for running MySQL or GUI tests. No verified live MySQL result is claimed.
