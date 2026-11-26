# Hotel Revenue Data Project FP

This is a data project that consists of extracting revenue data from an existing excel spreadsheet to
a database and analysing it to answer some simple questions. The original project ideia can be found
[here](https://absentdata.com/data-analysis/data-analysis-mastery-step-by-step-portfolio-project-guide/).

The Questions to answer:

- [x] "Is our hotel revenue growing by year?"
- [x] "Should we increase our parking size?"
- [x] "What trends can we see in the data?"

## The Pipeline

1. create the mysql database
2. querry data with SQL
3. integrate with powerBI
4. create visualizations on powerBI

## Running

1. First configure the database using the `.env`. See `./.env.example`;
2. Run `uv run main.py` to load the data into the database;
3. configure the PowerBI database connection with querries commented with "For PowerBI";

## Results
The powerBI visualization can be seen in `./output/report.pdf`.
