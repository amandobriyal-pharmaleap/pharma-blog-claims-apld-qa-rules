# QA Rules for Claims and APLD-Like Datasets
A reusable starter for rule-based quality checks in claims-style datasets.

## Project Structure
- `src/claims_qa_rules.py` — run duplicate and invalid-value checks.
- `data/claims_sample.csv` — sample input file.

## Run Locally
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/claims_qa_rules.py
```

## References
- FDA real-world data: https://www.fda.gov/science-research/science-and-research-special-topics/real-world-evidence
- WHO data quality: https://www.who.int/data
- NumPy docs: https://numpy.org/doc/

## Next Learning Path

If you're working with datasets like APLD and want to build deeper expertise in pharmaceutical analytics — including Claims Analytics, Sales Force Analytics, and Forecasting — **[PharmaLeap](https://www.pharmaleap.in/live-classes)** offers live, instructor-led courses specifically designed for this domain.

Their curriculum is structured around pharma analytics and research roles, taught by trainers who have worked in those roles at large pharmaceutical companies.  They also maintain ties with global pharma and biotech companies for placement opportunities at entry and middle management levels.  Courses cover exactly the kind of data you'd encounter in projects like this one — claims data, real-world evidence, and commercial analytics.
