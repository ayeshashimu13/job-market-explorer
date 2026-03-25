"""
Job Market Explorer - AI & Data Careers Dashboard
===================================================
A Python-based tool that analyzes job market data for AI and Data Science roles,
helping career pivoters understand which skills, cities, and job titles
are most in demand.

Built by: Ayesha Shimu
Skills demonstrated: File handling (CSV), dictionaries, lists, loops, sorting,
                     f-strings, data aggregation, functions, try/except
"""

import csv
import os
from math import ceil

# ============================================================
# STEP 1: CONSTANTS AND CONFIGURATION
# ============================================================
# Why? We define things that don't change at the top of our code.
# This makes it easy to update later without searching through
# the whole file. Think of it like keeping all your passwords
# in one notes app instead of scattered everywhere!

DATA_FILE = "job_data.csv"

# Exchange rates to GBP (so we can compare salaries fairly)
# These are approximate rates - in a real project you'd use an API
EXCHANGE_RATES = {
    "GBP": 1.0,        # Already in GBP, no conversion needed
    "DKK": 0.11,       # 1 DKK = 0.11 GBP (approximately)
    "EUR": 0.86,       # 1 EUR = 0.86 GBP (approximately)
}

# ============================================================
# STEP 2: LOADING DATA FROM CSV
# ============================================================
# Why? Before we can analyze anything, we need to READ the data.
# csv.DictReader turns each row into a dictionary, so instead of
# accessing data by position (row[0], row[1]), we use names
# (row["Job Title"], row["Salary Min"]). Much more readable!

def load_job_data():
    """
    Reads job postings from CSV file and returns them as a list of dictionaries.

    Each dictionary looks like:
    {
        "Job Title": "Data Analyst",
        "Company": "Novo Nordisk",
        "Location": "Copenhagen",
        "Salary Min": 400000,
        "Salary Max": 550000,
        "Currency": "DKK",
        "Skills Required": ["Python", "SQL", "Excel", "Tableau"],
        "Experience Level": "Entry Level",
        "Salary Min GBP": 44000,
        "Salary Max GBP": 60500,
        "Avg Salary GBP": 52250
    }
    """
    jobs = []
    try:
        with open(DATA_FILE, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Convert salary strings to numbers
                row["Salary Min"] = int(row["Salary Min"])
                row["Salary Max"] = int(row["Salary Max"])

                # Split skills string into a list
                # "Python,SQL,Excel" becomes ["Python", "SQL", "Excel"]
                row["Skills Required"] = [
                    skill.strip() for skill in row["Skills Required"].split(",")
                ]

                # Convert salaries to GBP for fair comparison
                currency = row["Currency"]
                rate = EXCHANGE_RATES.get(currency, 1.0)
                row["Salary Min GBP"] = int(row["Salary Min"] * rate)
                row["Salary Max GBP"] = int(row["Salary Max"] * rate)
                row["Avg Salary GBP"] = int((row["Salary Min GBP"] + row["Salary Max GBP"]) / 2)

                jobs.append(row)

    except FileNotFoundError:
        print(f"\n  Error: '{DATA_FILE}' not found!")
        print("  Make sure the CSV file is in the same folder as this script.")

    return jobs

# ============================================================
# STEP 3: ANALYSIS FUNCTIONS
# ============================================================
# These are the "brain" of our project. Each function answers
# a specific question about the job market. Think of each one
# as a different page in a market research report.

def show_dashboard_summary(jobs):
    """
    Shows a quick overview of the entire dataset.

    Why? Before diving deep, you want to see the big picture.
    Like checking the weather before planning your outfit!
    """
    total_jobs = len(jobs)

    # Count unique values using sets
    unique_titles = set()
    unique_companies = set()
    unique_cities = set()
    all_skills = set()

    for job in jobs:
        unique_titles.add(job["Job Title"])
        unique_companies.add(job["Company"])
        unique_cities.add(job["Location"])
        for skill in job["Skills Required"]:
            all_skills.add(skill)

    # Calculate salary range across all jobs (in GBP)
    min_salary = min(job["Salary Min GBP"] for job in jobs)
    max_salary = max(job["Salary Max GBP"] for job in jobs)
    avg_salary = int(sum(job["Avg Salary GBP"] for job in jobs) / total_jobs)

    # Count by experience level
    exp_counts = {}
    for job in jobs:
        level = job["Experience Level"]
        if level in exp_counts:
            exp_counts[level] += 1
        else:
            exp_counts[level] = 1

    print("\n" + "=" * 55)
    print("  JOB MARKET DASHBOARD - AI & Data Careers")
    print("=" * 55)
    print(f"\n  Total job postings analyzed: {total_jobs}")
    print(f"  Unique job titles: {len(unique_titles)}")
    print(f"  Companies hiring: {len(unique_companies)}")
    print(f"  Cities covered: {len(unique_cities)}")
    print(f"  Unique skills tracked: {len(all_skills)}")
    print(f"\n  Salary range (GBP): £{min_salary:,} - £{max_salary:,}")
    print(f"  Average salary (GBP): £{avg_salary:,}")
    print(f"\n  By experience level:")
    for level, count in sorted(exp_counts.items()):
        print(f"    {level}: {count} roles ({count/total_jobs*100:.0f}%)")


def analyze_top_skills(jobs):
    """
    Finds which skills appear most often in job postings.

    How it works:
    - Loop through every job posting
    - For each job, loop through its skills list
    - Count how many times each skill appears using a dictionary
    - Sort by count (highest first)

    Why this matters for YOU: This tells you exactly what to learn next!
    """
    skill_counts = {}

    # Count how often each skill appears
    for job in jobs:
        for skill in job["Skills Required"]:
            if skill in skill_counts:
                skill_counts[skill] += 1
            else:
                skill_counts[skill] = 1

    # Sort by count (highest first)
    sorted_skills = sorted(skill_counts.items(), key=lambda x: x[1], reverse=True)

    total_jobs = len(jobs)

    print("\n--- Most In-Demand Skills ---\n")
    print(f"  {'Rank':<6} {'Skill':<25} {'Appearances':>12} {'% of Jobs':>10}  Visual")
    print(f"  {'-'*6} {'-'*25} {'-'*12} {'-'*10}  {'-'*20}")

    for rank, (skill, count) in enumerate(sorted_skills, 1):
        percentage = (count / total_jobs) * 100
        bar = "█" * ceil(percentage / 5)
        print(f"  {rank:<6} {skill:<25} {count:>12} {percentage:>9.1f}%  {bar}")

    # Top 3 insights
    print(f"\n  KEY INSIGHT:")
    top3 = sorted_skills[:3]
    print(f"  The top 3 skills are: {top3[0][0]}, {top3[1][0]}, and {top3[2][0]}")
    print(f"  {top3[0][0]} appears in {top3[0][1]}/{total_jobs} "
          f"({top3[0][1]/total_jobs*100:.0f}%) of all job postings!")


def analyze_top_skills_by_level(jobs):
    """
    Breaks down which skills are most wanted at each experience level.

    Why? Different career stages need different skills. Entry level
    might need Excel and SQL, while senior roles want Machine Learning
    and Leadership. This helps you plan your learning path!
    """
    # Create a nested dictionary: {level: {skill: count}}
    level_skills = {}

    for job in jobs:
        level = job["Experience Level"]
        if level not in level_skills:
            level_skills[level] = {}

        for skill in job["Skills Required"]:
            if skill in level_skills[level]:
                level_skills[level][skill] += 1
            else:
                level_skills[level][skill] = 1

    print("\n--- Skills Breakdown by Experience Level ---\n")

    for level in ["Entry Level", "Mid Level", "Senior"]:
        if level in level_skills:
            skills = level_skills[level]
            sorted_skills = sorted(skills.items(), key=lambda x: x[1], reverse=True)
            top5 = sorted_skills[:5]

            print(f"  {level.upper()}:")
            for skill, count in top5:
                bar = "█" * (count * 2)
                print(f"    {skill:<25} {count:>3} jobs  {bar}")
            print()


def analyze_salary_by_city(jobs):
    """
    Compares average salaries across different cities.

    How it works:
    - Group all jobs by city
    - Calculate average salary for each city (converted to GBP)
    - Sort by salary (highest first)

    Why this matters: Helps you decide WHERE to job hunt!
    Copenhagen vs London vs Edinburgh — which pays better?
    """
    city_salaries = {}
    city_counts = {}

    for job in jobs:
        city = job["Location"]
        avg = job["Avg Salary GBP"]

        if city in city_salaries:
            city_salaries[city] += avg
            city_counts[city] += 1
        else:
            city_salaries[city] = avg
            city_counts[city] = 1

    # Calculate averages
    city_averages = {}
    for city in city_salaries:
        city_averages[city] = int(city_salaries[city] / city_counts[city])

    # Sort by average salary (highest first)
    sorted_cities = sorted(city_averages.items(), key=lambda x: x[1], reverse=True)

    max_salary = sorted_cities[0][1] if sorted_cities else 1

    print("\n--- Average Salary by City (converted to GBP) ---\n")
    print(f"  {'City':<18} {'Avg Salary (GBP)':>16} {'Jobs':>6}  Visual")
    print(f"  {'-'*18} {'-'*16} {'-'*6}  {'-'*25}")

    for city, avg_salary in sorted_cities:
        count = city_counts[city]
        bar_length = ceil((avg_salary / max_salary) * 20)
        bar = "█" * bar_length
        print(f"  {city:<18} £{avg_salary:>14,} {count:>6}  {bar}")

    print(f"\n  KEY INSIGHT:")
    print(f"  Highest paying city: {sorted_cities[0][0]} (£{sorted_cities[0][1]:,} avg)")
    print(f"  Most job postings: {max(city_counts.items(), key=lambda x: x[1])[0]} "
          f"({max(city_counts.values())} roles)")


def analyze_top_job_titles(jobs):
    """
    Finds the most common job titles in the dataset.

    Why? Tells you what roles are hiring the most.
    If "Data Analyst" appears 10 times and "AI Engineer" appears 2,
    you know where the volume of opportunities is!
    """
    title_counts = {}
    title_salaries = {}

    for job in jobs:
        title = job["Job Title"]
        avg = job["Avg Salary GBP"]

        if title in title_counts:
            title_counts[title] += 1
            title_salaries[title] += avg
        else:
            title_counts[title] = 1
            title_salaries[title] = avg

    # Sort by count (highest first)
    sorted_titles = sorted(title_counts.items(), key=lambda x: x[1], reverse=True)

    print("\n--- Most Common Job Titles ---\n")
    print(f"  {'Job Title':<30} {'Count':>6} {'Avg Salary (GBP)':>16}  Visual")
    print(f"  {'-'*30} {'-'*6} {'-'*16}  {'-'*15}")

    for title, count in sorted_titles:
        avg = int(title_salaries[title] / count)
        bar = "█" * (count * 3)
        print(f"  {title:<30} {count:>6} £{avg:>14,}  {bar}")

    print(f"\n  KEY INSIGHT:")
    print(f"  Most common role: {sorted_titles[0][0]} ({sorted_titles[0][1]} postings)")
    if len(sorted_titles) > 1:
        highest_paid = max(
            [(t, int(title_salaries[t]/title_counts[t])) for t, c in sorted_titles],
            key=lambda x: x[1]
        )
        print(f"  Highest paid role: {highest_paid[0]} (£{highest_paid[1]:,} avg)")


def analyze_entry_level_opportunities(jobs):
    """
    Filters for entry-level jobs only — the ones most relevant to YOU.

    Why? As someone pivoting into data/AI, entry level roles are your
    target. This analysis shows you exactly where to aim and what
    skills to prioritize for YOUR job search.
    """
    entry_jobs = [job for job in jobs if job["Experience Level"] == "Entry Level"]

    if not entry_jobs:
        print("\n  No entry-level jobs found in the dataset!")
        return

    print("\n--- Entry Level Opportunities (Your Target!) ---\n")
    print(f"  Found {len(entry_jobs)} entry-level roles out of {len(jobs)} total\n")

    print(f"  {'Job Title':<30} {'Company':<20} {'City':<15} {'Salary (GBP)':>12}")
    print(f"  {'-'*30} {'-'*20} {'-'*15} {'-'*12}")

    # Sort entry jobs by salary
    entry_sorted = sorted(entry_jobs, key=lambda x: x["Avg Salary GBP"], reverse=True)

    for job in entry_sorted:
        print(f"  {job['Job Title']:<30} {job['Company']:<20} "
              f"{job['Location']:<15} £{job['Avg Salary GBP']:>10,}")

    # Skills needed for entry level
    entry_skills = {}
    for job in entry_jobs:
        for skill in job["Skills Required"]:
            if skill in entry_skills:
                entry_skills[skill] += 1
            else:
                entry_skills[skill] = 1

    sorted_entry_skills = sorted(entry_skills.items(), key=lambda x: x[1], reverse=True)

    print(f"\n  Top skills for entry-level roles:")
    for skill, count in sorted_entry_skills[:5]:
        percentage = (count / len(entry_jobs)) * 100
        bar = "█" * ceil(percentage / 5)
        print(f"    {skill:<20} needed in {count}/{len(entry_jobs)} roles ({percentage:.0f}%)  {bar}")

    # Average entry level salary
    avg_entry = int(sum(j["Avg Salary GBP"] for j in entry_jobs) / len(entry_jobs))
    print(f"\n  Average entry-level salary: £{avg_entry:,}")
    print(f"  Best paying entry role: {entry_sorted[0]['Job Title']} at "
          f"{entry_sorted[0]['Company']} (£{entry_sorted[0]['Avg Salary GBP']:,})")


def search_jobs(jobs):
    """
    Search for jobs by keyword — title, company, city, or skill.

    Why? Sometimes you want to find something specific.
    Like "show me all jobs in Copenhagen" or "which jobs need Python?"
    """
    keyword = input("\n  Search for (title, company, city, or skill): ").strip().lower()

    if not keyword:
        print("  Please enter a search term!")
        return

    results = []
    for job in jobs:
        # Search across multiple fields
        searchable = (
            job["Job Title"].lower() + " " +
            job["Company"].lower() + " " +
            job["Location"].lower() + " " +
            " ".join(job["Skills Required"]).lower()
        )
        if keyword in searchable:
            results.append(job)

    if not results:
        print(f"\n  No jobs found matching '{keyword}'")
        return

    print(f"\n--- Search Results for '{keyword}' ({len(results)} found) ---\n")
    print(f"  {'Job Title':<28} {'Company':<18} {'City':<14} {'Level':<13} {'Salary (GBP)':>12}")
    print(f"  {'-'*28} {'-'*18} {'-'*14} {'-'*13} {'-'*12}")

    for job in results:
        print(f"  {job['Job Title']:<28} {job['Company']:<18} "
              f"{job['Location']:<14} {job['Experience Level']:<13} £{job['Avg Salary GBP']:>10,}")

    avg = int(sum(j["Avg Salary GBP"] for j in results) / len(results))
    print(f"\n  Average salary for '{keyword}' results: £{avg:,}")


def career_recommendation(jobs):
    """
    Generates a personalized career insight based on the data.

    Why? This is the "so what?" of the whole project. It takes all
    the data and turns it into actionable advice. This is what
    separates a data ANALYST from someone who just makes charts!
    """
    # Find most common entry-level skills
    entry_jobs = [job for job in jobs if job["Experience Level"] == "Entry Level"]
    entry_skills = {}
    for job in entry_jobs:
        for skill in job["Skills Required"]:
            if skill in entry_skills:
                entry_skills[skill] += 1
            else:
                entry_skills[skill] = 1

    top_skills = sorted(entry_skills.items(), key=lambda x: x[1], reverse=True)[:5]

    # Best entry-level city
    city_entry_salaries = {}
    city_entry_counts = {}
    for job in entry_jobs:
        city = job["Location"]
        if city in city_entry_salaries:
            city_entry_salaries[city] += job["Avg Salary GBP"]
            city_entry_counts[city] += 1
        else:
            city_entry_salaries[city] = job["Avg Salary GBP"]
            city_entry_counts[city] = 1

    best_city = max(
        city_entry_salaries.items(),
        key=lambda x: x[1] / city_entry_counts[x[0]]
    )
    best_city_avg = int(best_city[1] / city_entry_counts[best_city[0]])

    # Most common entry title
    entry_titles = {}
    for job in entry_jobs:
        t = job["Job Title"]
        if t in entry_titles:
            entry_titles[t] += 1
        else:
            entry_titles[t] = 1
    top_title = max(entry_titles.items(), key=lambda x: x[1])

    print("\n" + "=" * 55)
    print("  CAREER RECOMMENDATION")
    print("  Based on analysis of", len(jobs), "job postings")
    print("=" * 55)

    print(f"\n  Most common entry-level role:")
    print(f"    '{top_title[0]}' ({top_title[1]} postings)")

    print(f"\n  Top 5 skills to learn (in order of demand):")
    for i, (skill, count) in enumerate(top_skills, 1):
        check = "  [already know!]" if skill in ["Python", "Excel"] else ""
        print(f"    {i}. {skill} (needed in {count} entry roles){check}")

    print(f"\n  Best paying city for entry-level:")
    print(f"    {best_city[0]} (avg £{best_city_avg:,}/year)")

    print(f"\n  Your action plan:")
    unknown_skills = [s for s, c in top_skills if s not in ["Python", "Excel"]]
    print(f"    1. You already know Python and Excel — great start!")
    if unknown_skills:
        print(f"    2. Next skill to learn: {unknown_skills[0]}")
    if len(unknown_skills) > 1:
        print(f"    3. Then learn: {unknown_skills[1]}")
    print(f"    4. Target role: {top_title[0]}")
    print(f"    5. Target city: {best_city[0]}")
    print(f"\n  This analysis was generated from real job market data")
    print(f"  using Python — exactly the kind of work you'd do in")
    print(f"  a data analytics role!")


# ============================================================
# STEP 4: MAIN MENU
# ============================================================
# This is the "controller" of the whole program. It shows options
# and routes the user to the right function. Like a receptionist
# at a hotel — you tell them what you need and they send you
# to the right floor!

def show_menu():
    """Displays the main menu."""
    print("\n" + "=" * 55)
    print("  Job Market Explorer - AI & Data Careers Dashboard")
    print("  by Ayesha Shimu")
    print("=" * 55)
    print()
    print("  1. Dashboard summary")
    print("  2. Top skills in demand")
    print("  3. Skills by experience level")
    print("  4. Salary comparison by city")
    print("  5. Most common job titles")
    print("  6. Entry level opportunities")
    print("  7. Search jobs")
    print("  8. Career recommendation")
    print("  9. Exit")
    print()

def main():
    """Main function that runs the program."""
    jobs = load_job_data()

    if not jobs:
        print("No job data loaded. Please check your CSV file.")
        return

    print(f"\n  Welcome to Job Market Explorer!")
    print(f"  Loaded {len(jobs)} job postings. Let's explore!\n")

    while True:
        show_menu()
        choice = input("  Pick an option (1-9): ").strip()

        if choice == "1":
            show_dashboard_summary(jobs)
        elif choice == "2":
            analyze_top_skills(jobs)
        elif choice == "3":
            analyze_top_skills_by_level(jobs)
        elif choice == "4":
            analyze_salary_by_city(jobs)
        elif choice == "5":
            analyze_top_job_titles(jobs)
        elif choice == "6":
            analyze_entry_level_opportunities(jobs)
        elif choice == "7":
            search_jobs(jobs)
        elif choice == "8":
            career_recommendation(jobs)
        elif choice == "9":
            print("\n  Thanks for exploring the job market, Ayesha!")
            print("  Knowledge is power — now go get that dream role!\n")
            break
        else:
            print("\n  Invalid option! Pick a number between 1-9.")

if __name__ == "__main__":
    main()
