# Exploratory Data Analysis Findings: Student Performance

## Dataset Overview
The dataset contains **2,000 student records** analyzing various performance metrics, demographics, and behavioral factors.

### Data Quality & Profiling
- **Missing Values**: 
  - `commute_minutes`: 181 missing entries.
  - `scholarship`: 389 missing entries.
- **Data Distribution**:
  - **GPA**: Mean 2.77 (Std: 0.43). The distribution is roughly normal with a slight negative skew (tail towards lower GPAs).
  - **Study Hours**: Students study on average 14.9 hours per week (range: 1 - 33 hours).
  - **Attendance**: Average attendance is 77.5%, with high density around the median but notable outliers below 60%.

## Key Insights from Visualizations

1.  **GPA Distribution** (`dist_gpa.png`): Shows most students cluster between 2.5 and 3.2, with few students achieving perfect 4.0 or failing below 1.5.
2.  **Attendance vs. Performance** (`dist_attendance.png`): High concentration of students in the 70-90% attendance range.
3.  **Department Performance** (`gpa_by_dept.png`): Box plots reveal that median GPA is remarkably consistent across Biology, Business, Computer Science, Engineering, and Mathematics. No single department significantly outperforms others.
4.  **Correlations** (`correlation_heatmap.png`): Significant positive correlations were observed between **study hours** and **GPA**, as well as **attendance** and **GPA**.

## Statistical Hypothesis Testing

### 1. GPA vs. Internship Status (T-Test)
- **Null Hypothesis ($H_0$)**: There is no difference in GPA between students with internships and those without.
- **Result**: T-statistic = 13.5644, **P-value < 0.0001**.
- **Interpretation**: **Reject the Null Hypothesis.** There is a statistically significant difference in GPA performance based on internship status. Students with internships tend to have higher GPAs.

### 2. GPA variation across Departments (ANOVA)
- **Null Hypothesis ($H_0$)**: Mean GPA is the same across all departments.
- **Result**: F-statistic = 0.6671, **P-value = 0.6148**.
- **Interpretation**: **Fail to Reject the Null Hypothesis.** Academic performance (GPA) does not vary significantly by department. Talent and success are distributed evenly across the various fields of study.

## Conclusion
The analysis highlights that while behavioral factors like study time and internship participation are strong predictors of academic success, the choice of department does not appear to impact a student's GPA outcomes.
