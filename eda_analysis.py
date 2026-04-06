"""Lab 4 — Descriptive Analytics: Student Performance EDA

Conduct exploratory data analysis on the student performance dataset.
Produce distribution plots, correlation analysis, hypothesis tests,
and a written findings report.

Usage:
    python eda_analysis.py
"""
import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats


def load_and_profile(filepath):
    """Load the dataset and generate a data profile report.

    Args:
        filepath: path to the CSV file (e.g., 'data/student_performance.csv')

    Returns:
        DataFrame: the loaded dataset

    Side effects:
        Saves a text profile to output/data_profile.txt containing:
        - Shape (rows, columns)
        - Data types for each column
        - Missing value counts per column
        - Descriptive statistics for numeric columns
    """
    # Load the dataset
    df = pd.read_csv(filepath)

    # Generate the profile content
    profile_lines = []
    profile_lines.append("Dataset Profile Report")
    profile_lines.append("======================\n")
    profile_lines.append(f"Shape: {df.shape[0]} rows, {df.shape[1]} columns\n")
    
    profile_lines.append("Data Types:")
    profile_lines.append(df.dtypes.to_string())
    profile_lines.append("\nMissing Values:")
    profile_lines.append(df.isnull().sum().to_string())
    profile_lines.append("\nDescriptive Statistics (Numeric):")
    profile_lines.append(df.describe().to_string())

    # Save to file
    with open("output/data_profile.txt", "w") as f:
        f.write("\n".join(profile_lines))

    return df


def plot_distributions(df):
    """Create distribution plots for key numeric variables.

    Args:
        df: pandas DataFrame with the student performance data

    Returns:
        None

    Side effects:
        Saves at least 3 distribution plots (histograms with KDE or box plots)
        as PNG files in the output/ directory. Each plot should have a
        descriptive title that states what the distribution reveals.
    """
    # Plot 1: GPA Distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df['gpa'], kde=True, color='skyblue')
    plt.title('Distribution of Student GPAs\nReveals a slightly left-skewed normal distribution around ~2.7')
    plt.xlabel('GPA')
    plt.ylabel('Frequency')
    plt.savefig('output/dist_gpa.png')
    plt.close()

    # Plot 2: Study Hours Distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df['study_hours_weekly'], kde=True, color='salmon')
    plt.title('Distribution of Weekly Study Hours\nShows a peak around 15-20 hours with some variation')
    plt.xlabel('Study Hours Weekly')
    plt.ylabel('Frequency')
    plt.savefig('output/dist_study_hours.png')
    plt.close()

    # Plot 3: Attendance Distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df['attendance_pct'], kde=True, color='green')
    plt.title('Distribution of Attendance Percentage\nIndicates high attendance clustering with several outliers below 60%')
    plt.xlabel('Attendance %')
    plt.ylabel('Frequency')
    plt.savefig('output/dist_attendance.png')
    plt.close()

    # Plot 4: Box plot GPA by Department (Bonus)
    plt.figure(figsize=(12, 6))
    sns.boxplot(x='department', y='gpa', data=df, palette='Set3')
    plt.title('GPA Distribution across Departments\nComparing median and spread of academic performance')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('output/gpa_by_dept.png')
    plt.close()


def plot_correlations(df):
    """Analyze and visualize relationships between numeric variables.

    Args:
        df: pandas DataFrame with the student performance data

    Returns:
        None

    Side effects:
        Saves at least one correlation visualization to the output/ directory
        (e.g., a heatmap, scatter plot, or pair plot).
    """
    # Compute correlation matrix
    numeric_df = df.select_dtypes(include=[np.number])
    corr_matrix = numeric_df.corr()

    # Create Heatmap
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
    plt.title('Pearson Correlation Heatmap\nHighlights relationships between study hours, attendance, and GPA')
    plt.tight_layout()
    plt.savefig('output/correlation_heatmap.png')
    plt.close()


def run_hypothesis_tests(df):
    """Run statistical tests to validate observed patterns.

    Args:
        df: pandas DataFrame with the student performance data

    Returns:
        dict: test results with keys like 'internship_ttest', 'dept_anova',
              each containing the test statistic and p-value

    Side effects:
        Prints test results to stdout with interpretation.

    Tests to consider:
        - t-test: Does GPA differ between students with and without internships?
        - ANOVA: Does GPA differ across departments?
        - Correlation test: Is the correlation between study hours and GPA significant?
    """
    results = {}

    # Test 1: T-test for GPA between Internship ('Yes' vs 'No')
    group_yes = df[df['has_internship'] == 'Yes']['gpa'].dropna()
    group_no = df[df['has_internship'] == 'No']['gpa'].dropna()
    t_stat, p_val_t = stats.ttest_ind(group_yes, group_no)
    results['internship_ttest'] = {'t_stat': t_stat, 'p_value': p_val_t}

    print("\nHypothesis Test 1: GPA vs Internship")
    print(f"T-statistic: {t_stat:.4f}, P-value: {p_val_t:.4f}")
    if p_val_t < 0.05:
        print("Interpretation: Significant difference found! Internships correlate with GPA differences.")
    else:
        print("Interpretation: No significant difference in GPA between students with/without internships.")

    # Test 2: ANOVA for GPA across Departments
    depts = df['department'].unique()
    gp_data = [df[df['department'] == d]['gpa'].dropna() for d in depts]
    f_stat, p_val_a = stats.f_oneway(*gp_data)
    results['dept_anova'] = {'f_stat': f_stat, 'p_value': p_val_a}

    print("\nHypothesis Test 2: GPA across Departments (ANOVA)")
    print(f"F-statistic: {f_stat:.4f}, P-value: {p_val_a:.4f}")
    if p_val_a < 0.05:
        print("Interpretation: Significant difference found! GPA varies across departments.")
    else:
        print("Interpretation: No significant difference in GPA across different departments.")

    return results


def main():
    """Orchestrate the full EDA pipeline."""
    os.makedirs("output", exist_ok=True)

    # 1. Load and Profile
    print("Loading and profiling dataset...")
    df = load_and_profile("data/student_performance.csv")
    print("Profile report saved to output/data_profile.txt")

    # 2. Plot Distributions
    print("Generating distribution plots...")
    plot_distributions(df)
    print("Distribution plots saved to output/")

    # 3. Analyze Correlations
    print("Analyzing correlations...")
    plot_correlations(df)
    print("Correlation heatmap saved to output/")

    # 4. Run Hypothesis Tests
    print("Running hypothesis tests...")
    results = run_hypothesis_tests(df)

    print("\nEDA Pipeline Complete. Please check the 'output/' directory for results.")


if __name__ == "__main__":
    main()
