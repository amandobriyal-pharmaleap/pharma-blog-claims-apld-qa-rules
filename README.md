# QA Rules for Claims and APLD-Like Datasets

A reusable starter for rule-based quality checks in claims-style datasets.

## Project Structure
- `src/claims_qa_rules.py` run duplicate and invalid-value checks.
- `data/claims_sample.csv` sample input file.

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

## Next learning path
Live Courses: https://www.pharmaleap.in/live-classes
