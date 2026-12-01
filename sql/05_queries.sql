USE UniversityProject1DB;

SELECT StudentID,StudentName,Age,DeptName,StudentStatus
FROM v_StudentDirectory ORDER BY DeptName,StudentName;

SELECT s.StudentID,CONCAT(s.FirstName,' ',s.FamilyName) AS StudentName,
       COUNT(p.PhoneNumber) AS PhoneCount
FROM Student s JOIN StudentPhone p ON s.StudentID=p.StudentID
GROUP BY s.StudentID,s.FirstName,s.FamilyName HAVING COUNT(p.PhoneNumber)>1;

SELECT p.CourseCode,c.CourseTitle,p.PrerequisiteCourseCode,
       required.CourseTitle AS PrerequisiteTitle
FROM CoursePrerequisite p JOIN Course c ON p.CourseCode=c.CourseCode
JOIN Course required ON p.PrerequisiteCourseCode=required.CourseCode;

SELECT * FROM v_SectionCapacity WHERE Semester='Fall' AND AcademicYear=2026
ORDER BY CourseCode,SectionNo;

SELECT * FROM v_RegistrationDetails
WHERE Semester='Fall' AND AcademicYear=2026 ORDER BY RegistrationID;

SELECT DISTINCT s.StudentID,s.FirstName,s.FamilyName
FROM Student s JOIN Registration r ON s.StudentID=r.StudentID
WHERE r.RegistrationStatus='Completed'
  AND r.FinalMark > (SELECT AVG(FinalMark) FROM Registration
                     WHERE RegistrationStatus='Completed' AND FinalMark IS NOT NULL);

CALL GetSectionPerformanceReport('Fall',2026);
