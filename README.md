# BCS306 Project 1 — Submission files
Official merged UniversityProject1DB implementation. Technical report supplied separately.

1. Install MySQL 8.0.16+ and MySQL Workbench.
2. As a local administrator, replace the three CHANGE_ME_* values in sql/ALL_IN_ONE_SETUP.sql with your own local passwords. Run the script once. WARNING: it drops and rebuilds UniversityProject1DB.
3. Run sql/07_assert_baseline.sql before changing the sample data. Alternatively run SQL files 01–05 in order instead of the combined setup.
4. Run python -m pip install -r requirements.txt, then python app/main.py.
5. Sign in using p1_registrar, p1_officer or p1_report and your configured password.

Open docs/ERD.drawio in diagrams.net. The demonstration queries are in sql/06_demo_tests.sql. The expected baseline report is in docs/EXPECTED_BASELINE_REPORT.csv.
