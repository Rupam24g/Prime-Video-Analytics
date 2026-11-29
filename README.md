# Prime Video Content & Catalogue Analytics

An independent portfolio project demonstrating catalogue analytics, Python data preparation and a Power BI-ready dashboard design. The generator creates a **synthetic** catalogue so the project runs without scraping or implying access to Prime Video internal data.

## Questions
- How is catalogue volume distributed by release year, genre and content type?
- What share of titles have incomplete metadata?
- How do runtime and release-year distributions vary?
- How can a catalogue dashboard support descriptive reviews?

## Run
```bash
pip install -r requirements.txt
python src/generate_catalogue.py --rows 500 --output data/processed/catalogue.csv --seed 17
python src/analyze_catalogue.py --input data/processed/catalogue.csv --output-dir outputs
streamlit run app.py
```

## Files
- `src/generate_catalogue.py` — reproducible synthetic data generator.
- `src/analyze_catalogue.py` — EDA and export pipeline.
- `app.py` — Streamlit dashboard over generated or uploaded CSV.
- `docs/dashboard_spec.md` — Power BI dashboard design.

## Disclosure
Not an official Amazon/Prime Video project. Generated records are synthetic and are not actual titles, viewing behaviour, subscribers, engagement or licensing data. Catalogue counts and genre patterns must not be interpreted as claims about Prime Video's real catalogue.
