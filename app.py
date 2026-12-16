"""Public dashboard using fictional records only."""
from dataclasses import asdict
import csv
import io
import streamlit as st
from radar_demo import SAMPLE, process

st.set_page_config(page_title="Opportunity Radar", page_icon="📡", layout="wide")
st.title("Opportunity Radar")
st.caption("Global opportunity intelligence | Interactive prototype")
st.warning("Synthetic demonstration only. No live listings or private data.")

results, duplicates = process(SAMPLE)
labels = {"matched": "Matched", "review": "Needs review", "excluded": "Excluded"}
rows = [dict(asdict(record), outcome=labels[bucket])
        for bucket, records in results.items() for record in records]

cols = st.columns(4)
cols[0].metric("Input records", len(SAMPLE))
cols[1].metric("Matched", len(results["matched"]))
cols[2].metric("Needs review", len(results["review"]))
cols[3].metric("Duplicates grouped", duplicates)

st.sidebar.header("Explore opportunities")
query = st.sidebar.text_input("Search title or organization").strip().casefold()
locations = sorted({row["location"] for row in rows})
selected_locations = st.sidebar.multiselect("Location", locations, default=locations)
selected_outcomes = st.sidebar.multiselect("Outcome", list(labels.values()), default=list(labels.values()))

visible = [row for row in rows
           if row["location"] in selected_locations
           and row["outcome"] in selected_outcomes
           and query in (row["title"] + " " + row["organization"]).casefold()]

st.subheader("Opportunity distribution")
st.bar_chart({"outcome": list(labels.values()),
              "count": [len(results[key]) for key in labels]},
             x="outcome", y="count")
st.subheader("Opportunity records")
st.caption(f"Showing {len(visible)} of {len(rows)} unique sample records")
if visible:
    st.dataframe(visible, hide_index=True)
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=list(visible[0]))
    writer.writeheader()
    writer.writerows(visible)
    st.download_button("Download filtered sample CSV", buffer.getvalue(), "sample_opportunities.csv", "text/csv")
else:
    st.info("No sample records match these filters.")

with st.expander("How the prototype works"):
    st.write("The Python engine groups duplicate records and uses predefined eligibility, application, relevance, funding and verification labels to classify fictional opportunities. It does not independently verify them or discover live opportunities.")
