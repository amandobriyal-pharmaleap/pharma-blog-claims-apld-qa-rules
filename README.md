# QA Rules for Claims and APLD-Like Datasets

Rule-based QA catches common issues before dashboarding or model fitting.

```python
import pandas as pd

df = pd.DataFrame({
    "patient_id": [1, 2, 2],
    "days_supply": [30, -7, 28],
})

qa = {
    "duplicate_patients": int(df["patient_id"].duplicated().sum()),
    "negative_days_supply": int((df["days_supply"] < 0).sum()),
}
print(qa)
```

## References
- FDA real-world data: https://www.fda.gov/science-research/science-and-research-special-topics/real-world-evidence
- WHO data quality overview: https://www.who.int/data
- NumPy docs: https://numpy.org/doc/

## Next learning path
For guided implementation practice with feedback loops, see Live Courses: https://www.pharmaleap.in/live-classes
