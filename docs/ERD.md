# University Project 1 — Official Entity Relationship Diagram

[Editable Draw.io diagram](ERD.drawio) (open in diagrams.net) · [Graphviz source](ERD.dot) · [SQL schema](../sql/01_schema.sql)

```mermaid
erDiagram
    DEPARTMENT ||--o{ INSTRUCTOR : "employs"
    DEPARTMENT ||--o{ STUDENT : "contains"
    DEPARTMENT ||--o{ COURSE : "offers"
    INSTRUCTOR ||--o| DEPARTMENT : "chairs (same dept)"
    INSTRUCTOR o|--o{ STUDENT : "advises"
    INSTRUCTOR ||--o{ SECTION : "teaches"
    STUDENT ||--o{ STUDENT_PHONE : "has"
    COURSE ||--o{ SECTION : "offers"
    COURSE ||--o{ COURSE_PREREQUISITE : "requires"
    COURSE ||--o{ COURSE_PREREQUISITE : "required by"
    SECTION ||--o{ SECTION_MEETING : "has"
    STUDENT ||--o{ REGISTRATION : "submits"
    SECTION ||--o{ REGISTRATION : "receives"
    REGISTRATION o|--o{ REGISTRATION_AUDIT : "historical snapshot (no FK)"
    DEPARTMENT {
        varchar DeptCode PK
        varchar DeptName UK
        varchar Office
        int ChairID FK,UK
    }
    INSTRUCTOR {
        int InstructorID PK
        varchar FirstName
        varchar MiddleName
        varchar FamilyName
        varchar Email UK
        varchar Specialization
        varchar OfficeExtension
        varchar DeptCode FK
    }
    STUDENT {
        int StudentID PK
        varchar FirstName
        varchar MiddleName
        varchar FamilyName
        date DateOfBirth
        varchar Email UK
        int AdmissionYear
        varchar StudentStatus
        varchar Street
        varchar City
        varchar Emirate
        varchar PostalCode
        varchar DeptCode FK
        int AdvisorID FK
    }
    STUDENT_PHONE {
        int StudentID PK,FK
        varchar PhoneNumber PK
    }
    COURSE {
        varchar CourseCode PK
        varchar CourseTitle
        int Credits
        int AcademicLevel
        varchar CourseStatus
        varchar DeptCode FK
    }
    COURSE_PREREQUISITE {
        varchar CourseCode PK,FK
        varchar PrerequisiteCourseCode PK,FK
    }
    SECTION {
        varchar CourseCode PK,FK
        varchar SectionNo PK
        varchar Semester PK
        int AcademicYear PK
        int MaximumCapacity
        varchar Classroom
        varchar DeliveryMode
        int InstructorID FK
    }
    SECTION_MEETING {
        varchar CourseCode PK,FK
        varchar SectionNo PK,FK
        varchar Semester PK,FK
        int AcademicYear PK,FK
        int MeetingNo PK
        varchar DayOfWeek
        time StartTime
        time EndTime
        varchar Room
    }
    REGISTRATION {
        int RegistrationID PK
        int StudentID FK
        varchar CourseCode FK
        varchar SectionNo FK
        varchar Semester FK
        int AcademicYear FK
        date RegistrationDate
        varchar RegistrationStatus
        decimal FinalMark
    }
    REGISTRATION_AUDIT {
        int AuditID PK
        int RegistrationID
        int StudentID
        varchar CourseCode
        varchar SectionNo
        varchar Semester
        int AcademicYear
        varchar EventType
        varchar OldStatus
        varchar NewStatus
        decimal OldFinalMark
        decimal NewFinalMark
        varchar DatabaseUser
        datetime EventTime
    }
```

The chair FK is composite `(ChairID, DeptCode) → Instructor(InstructorID, DeptCode)`; the instructor may chair zero or one department. Registration has one composite UNIQUE key `(StudentID, CourseCode, SectionNo, Semester, AcademicYear)`. The RegistrationAudit association is historical, **not an enforced foreign key**. SectionMeeting includes the full section key plus MeetingNo. The student age is derived in `v_StudentDirectory`.
