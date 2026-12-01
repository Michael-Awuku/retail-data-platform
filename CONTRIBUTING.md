# Contributing to retail-data-platform
This is one shared project with one shared grade. Follow these rules so we can work together without breaking each other's work.

## 1. The rules 
- One owner per file. Only the task owner edits a file. Need a change in someone else's file? Ask them, or ask the lead. 
- Never commit secrets. Do not commit *.env* , passwords, or *staging_dump.sql.* Copy *.env.example* to *.env* and fill in your own. 
- Never push straight to *main* . Use a branch and a pull request. 
- The source database is read-only and shared. Only the Extract team connects to Supabase. Everyone else uses the staging data dump (section 3). 
- Close your connections. Use the helpers in *src/db.py*  
- Small, frequent commits with clear messages gives us a mark.

## 2. One-time setup (every teammate) 
Use Python 3.12 (3.14 breaks some packages).

```bash
git clone <repo-url> 
cd retail-data-platform 
py -3.12 -m venv .venv 
.venv\Scripts\activate 
python -m pip install --upgrade pip 
python -m pip install -r requirements.txt 
copy .env.example .env 
```

Then: 
- Fill in *.env* (warehouse values for your own local Postgres; use *127.0.0.1* as host if *localhost* fails).
 - Create an empty database called *retail_dw* in your local Postgres. 
- Run *sql/warehouse_ddl.sql* in *retail_dw* to create the schemas and staging tables. 
- Load the staging data (next section)."

## 3. Getting the staging data (do NOT all run the loaders)
The whole team extracting at once would use up the shared Supabase connections. The Extract owner makes one dump and shares it privately (chat or drive, not Git): 

`bash 
pg_dump -h 127.0.0.1 -U postgres -n staging -f staging_dump.sql retail_dw
`
Everyone else restores it into their own empty *retail_dw:* 
`bash
psql -h 127.0.0.1 -U postgres -d retail_dw -f staging_dump.sql
`
 If *pg_dump* or *psql* is not found on your PC, use DBeaver instead: right-click the *staging* schema, then Tools > Backup to make it, or Tools > Restore to load it.

 ## 4. Daily workflow (branch, commit, pull request)
  Always start from an up-to-date *main:* 
  ```bash
  git checkout main 
  git pull 
  git checkout -b feature/D8-dim-customer 
  ```
  
  Branch name = *feature/<task-id>-short-name (task IDs are in docs/TASKS.md )*. Work, then commit only your own files: 
  ```bash
  git status git add path\to\your\file 
  git commit -m "Add dim_customer model with default address" 
  git push -u origin feature/D8-dim-customer 
  ```
  
  Then on GitHub: 
    1. Click Compare & pull request. 
    2. Title: *D8: dim_customer*. In the description say what you did and how you tested it. 
    3. Ask for a review. At least one teammate (not you) must approve. 
    4. After approval, click *Merge pull request*, then delete the branch. 
Before you start the next task, run *git checkout main* and *git pull*

## 5. Commit message style
Short, in the present tense, saying what changed. Eg; "Add stg_orders with status cleaning"

## 6. If you get a merge conflict
 It means two people edited the same file. Do not panic and do not force push. Tell the lead, and send a photo of the conflict. Never run *git push --force*

 ## 7. Review checklist (for the person approving)
 - [ ] Does it do what the task in *docs/TASKS.md* says? 
 - [ ] Does it follow the "Done when" line for that task? 
 - [ ] No *.env* , passwords, logs, or *target/* folders included? 
 - [ ] Does it run? (Run it, do not just read it.) 
 - [ ] Are names consistent with *docs/schema_design.md*? 
 
 ## 8. Project rules from the guide that affect everyone
 - The source database is read-only. Never write to it. 
 - The shared source has limited connections. Credentials stay in *.env*. 
 - The project must run from a fresh clone. The lead tests this at the end. 
 - All code and write-up must be the team's own work. 
 
 ## 9. Files that must never be committed
  Make sure *.gitignore* includes:
```bash
   .env 
   logs/ 
   dbt_project/target/ 
   dbt_project/dbt_packages/ 
   dbt_project/logs/ 
   staging_dump.sql
   ```