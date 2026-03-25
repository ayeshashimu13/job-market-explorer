# Job Market Explorer - AI & Data Careers Dashboard

A Python-based tool that analyzes job market data for AI and Data Science roles, helping career pivoters understand which skills, cities, and job titles are most in demand.

## Why I Built This

I'm pivoting from Supply Chain Management into Data Analytics and AI. Instead of just Googling "what skills do I need," I decided to use Python to analyze the job market myself. This project is proof that I can turn raw data into actionable career insights — which is exactly what a data analyst does.

## Features

- **Dashboard Summary** — Overview of the entire dataset: total jobs, companies, salary ranges, experience levels
- **Top Skills Analysis** — Which skills appear most in job postings, with visual bar charts and percentages
- **Skills by Experience Level** — What entry-level, mid-level, and senior roles require (so you can plan your learning path)
- **Salary by City** — Compare average salaries across cities with automatic currency conversion (DKK, GBP, EUR to GBP)
- **Common Job Titles** — Which roles are hiring the most, with average salary for each
- **Entry Level Opportunities** — Filtered view of just entry-level roles with skills breakdown
- **Job Search** — Search by keyword across titles, companies, cities, and skills
- **Career Recommendation** — Personalized action plan based on the data analysis

## Skills Demonstrated

- File handling (CSV read and parse)
- Dictionaries and nested data structures
- Lists, loops, and conditionals
- Sorting with lambda functions
- Functions and modular code design
- f-strings and string formatting
- Data aggregation and analysis
- Currency conversion logic
- try/except error handling

## How to Run

1. Make sure you have Python 3 installed
2. Clone this repository:
   ```
   git clone https://github.com/ayeshashimu13/job-market-explorer.git
   ```
3. Navigate to the project folder:
   ```
   cd job-market-explorer
   ```
4. Run the program:
   ```
   python3 job_market_explorer.py
   ```

## Sample Output

```
--- Most In-Demand Skills ---

  Rank   Skill                      Appearances  % of Jobs
  1      Python                              28      93.3%
  2      SQL                                 24      80.0%
  3      Excel                               12      40.0%
  4      Machine Learning                    11      36.7%
  5      Tableau                              7      23.3%

  KEY INSIGHT:
  Python appears in 28/30 (93%) of all job postings!
```

## Dataset

The dataset includes 30 job postings across 10 cities (Copenhagen, London, Edinburgh, Manchester, Leeds, Cambridge, Birmingham, Amsterdam, Stockholm, Billund) with real companies and realistic salary data in DKK, GBP, and EUR.

## About Me

**Ayesha Shimu** — Based in Copenhagen, Denmark. BBA in Supply Chain Management, pivoting into Data Analytics & AI. Currently applying to MSc programmes in the UK including Edinburgh (AI for Business), Warwick (Business Analytics & AI), Leeds (Business Analytics), and Manchester (Data Science for Management).

This project is part of my portfolio showcasing how Python and data analysis can empower career decisions.
